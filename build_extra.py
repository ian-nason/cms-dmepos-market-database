"""Independent complete official directory and complete DME category market extracts."""
from pathlib import Path
import csv,gzip,hashlib,json,shutil,datetime
import requests,duckdb
from decimal import Decimal
from build import q,sha,api,dump,RESERVE
ROOT=Path(__file__).resolve().parent
LOCK=json.loads(((ROOT/'cms-source-lock.json' if (ROOT/'cms-source-lock.json').exists() else ROOT.parent/'cms-registry/evidence/2026-11-29/cms-source-lock.json')).read_text())
def source(url,target,expected,exact=True):
 receipt=target.with_suffix('.receipt.json')
 if receipt.exists():
  rec=json.loads(receipt.read_text());assert rec['url']==url and sha(target)==rec['gzip_sha256'];return rec
 assert shutil.disk_usage(ROOT).free>RESERVE+3*expected+600*1024**2
 assert not target.exists();h=hashlib.sha256();n=0
 with requests.get(url,stream=True,timeout=(20,90),headers={'Accept-Encoding':'identity'}) as r:
  r.raise_for_status()
  with target.open('xb') as raw,gzip.GzipFile(filename='',mode='wb',fileobj=raw,mtime=0) as f:
   for b in r.iter_content(1048576):
    n+=len(b);assert n<=expected;assert shutil.disk_usage(ROOT).free>RESERVE+len(b);h.update(b);f.write(b)
 assert not exact or n==expected
 rec=dict(url=url,bytes=n,sha256=h.hexdigest(),gzip_sha256=sha(target),gzip_bytes=target.stat().st_size,retrieved_utc=datetime.datetime.now(datetime.timezone.utc).isoformat());dump(receipt,rec);return rec
def table(c,name,path,condition=None,encoding='utf-8-sig'):
 loadpath=path
 if encoding!='utf-8-sig':
  loadpath=path.with_name(path.name+'.utf8.csv.gz')
  if not loadpath.exists():
   with gzip.open(path,'rb') as source,gzip.open(loadpath,'wb') as out:
    for line in source:
     decoded=line.decode(encoding);assert decoded.encode(encoding)==line;out.write(decoded.encode('utf-8'))
 with gzip.open(path,'rt',encoding=encoding,newline='') as f:header=next(csv.reader(f))
 assert len(set(k.lower() for k in header))==len(header)
 c.execute('create or replace table '+q(name)+' as select * from read_csv(?,header=true,names=?,all_varchar=true,strict_mode=true,ignore_errors=false,force_not_null=?)'+(" where type_of_service='Durable Medical Equipment'" if condition else ''),[str(loadpath),header,header])
 cursor=c.execute('select * from '+q(name)+' order by rowid');count=0;all_count=0
 with gzip.open(path,'rt',encoding=encoding,newline='') as f:
  rdr=csv.reader(f);assert next(rdr)==header;batch=iter([])
  for row in rdr:
   all_count+=1;assert len(row)==len(header)
   if condition and row[header.index('type_of_service')]!='Durable Medical Equipment':continue
   actual=next(batch,None)
   if actual is None:batch=iter(cursor.fetchmany(4096));actual=next(batch,None)
   assert actual==tuple(row),(name,count,'cell mismatch');count+=1
  assert next(batch,None) is None and not cursor.fetchmany(1)
 return dict(table=name,source_rows=all_count,rows=count,columns=header,full_cell_equality=True,source_encoding=encoding,encoding_roundtrip_verified=True)
def metadata(c,name,n,url,desc):
 c.execute('create table if not exists _metadata(table_name varchar primary key,row_count bigint,description varchar,source_url varchar,built_at timestamp)');c.execute('insert into _metadata values(?,?,?,?,current_timestamp)',[name,n,desc,url])
 c.execute('create table if not exists _columns(table_name varchar,column_name varchar,data_type varchar,description varchar)');c.executemany('insert into _columns values(?,?,?,?)',[(name,x[0],'VARCHAR','Original CMS source text; see official dictionary') for x in c.execute('describe '+q(name)).fetchall()])
def directory():
 root=ROOT/'directory';root.mkdir(exist_ok=True)
 if (root/'VALIDATED.json').exists():return
 meta=api('https://data.cms.gov/provider-data/api/1/metastore/schemas/dataset/items/ct36-nrcq');dump(root/'metadata.json',meta);url=meta['distribution'][0]['downloadURL'];p=root/'directory.complete.csv.gz';rec=source(url,p,128*1024**2,exact=False)
 c=duckdb.connect(str(root/'directory.duckdb'),config={'threads':'1','memory_limit':'256MiB','max_temp_directory_size':'0B'})
 v=table(c,'supplier_directory',p);v['distinct_provider_ids']=c.execute('select count(distinct provider_id) from supplier_directory').fetchone()[0];metadata(c,'supplier_directory',v['rows'],url,'Complete CMS directory snapshot; provider_id is not assumed to be NPI')
 c.close();dump(root/'VALIDATED.json',dict(status='passed; public-client and publication gates pending',metadata=meta,receipt=rec,validation=v,database_sha256=sha(root/'directory.duckdb'),scope='Complete official current CSV snapshot, no historical completeness claim'))
 print('COMPLETE directory',v['rows'],flush=True)
 verify_directory_api()
def verify_directory_api():
 root=ROOT/'directory';v=json.loads((root/'VALIDATED.json').read_text());c=duckdb.connect(str(root/'directory.duckdb'),read_only=True)
 result=api('https://data.cms.gov/provider-data/api/1/datastore/query/ct36-nrcq/0',{'offset':v['validation']['rows']//2,'limit':3});assert result['count']==v['validation']['rows'] and len(result['results'])==3
 columns=v['validation']['columns']
 for row in result['results']:
  assert set(row)==set(columns)
  assert c.execute('select count(*) from supplier_directory where '+' and '.join(q(k)+' = ?' for k in columns),[row[k] if row[k] is not None else '' for k in columns]).fetchone()[0]>=1
 c.close();v['independent_api_count']=result['count'];v['independent_api_middle_sample']=result['results'];dump(root/'VALIDATED.json',v);print('PASS directory API',result['count'],flush=True)
def market():
 root=ROOT/'market';root.mkdir(exist_ok=True)
 if (root/'VALIDATED.json').exists():return
 c=duckdb.connect(str(root/'market.duckdb'),config={'threads':'1','memory_limit':'256MiB','max_temp_directory_size':'512MiB','temp_directory':str(root/'spill')});results=[]
 for d in [d for d in LOCK['datasets'] if 'Market' in d['title']]:
  f=d['files'][0];name='market_cbsa' if 'Core-Based' in d['title'] else 'market_state_county';receipt=root/(name+'.validation.json')
  if receipt.exists():results.append(json.loads(receipt.read_text()));continue
  p=root/(name+'.csv.gz');rec=source(f['url'],p,166136898 if name=='market_cbsa' else 797860697)
  encoding='cp1252' if name=='market_cbsa' else 'utf-8-sig'
  v=table(c,name,p,True,encoding=encoding);base='https://data.cms.gov/data-api/v1/dataset/'+f['api_id']+'/data';stats=api(base+'/stats',{'filter[type_of_service]':'Durable Medical Equipment'});assert stats['found_rows']==v['rows'] and stats['total_rows']==v['source_rows']
  sample=api(base,{'filter[type_of_service]':'Durable Medical Equipment','offset':v['rows']//2,'size':3})
  api_normalizations=[];keys=['reference_period','type_of_service','aggregation_level']+(['cbsa'] if name=='market_cbsa' else ['state','county'])
  for row in sample:
   # CMS CSV contains a leading tab in one State/County header; retain the exact
   # raw name and explicitly map stripped API names for comparison only.
   columns=v['columns'];assert {x.strip() for x in columns}==set(row)
   matches=c.execute('select * from '+q(name)+' where '+' and '.join(q(k)+' = ?' for k in keys),[row[k] for k in keys]).fetchall();assert len(matches)==1
   for k,value in zip(columns,matches[0]):
    expected=row[k.strip()] if row[k.strip()] is not None else ''
    if value==expected:continue
    assert k.startswith('average_number_of_') and Decimal(value)==Decimal(expected),(name,k,value,expected)
    api_normalizations.append(dict(column=k,csv_value=value,api_value=expected,rule='Exact Decimal equality for CMS API removal of trailing decimal zeros; CSV unchanged'))
  duplicates=c.execute('select count(*) from (select '+','.join(map(q,keys))+' from '+q(name)+' group by all having count(*)>1)').fetchone()[0];assert duplicates==0;v['unique_grain']=keys;v['api_comparison_normalizations']=api_normalizations
  v['period_counts']=c.execute('select reference_period,count(*) from '+q(name)+' group by 1 order by 1').fetchall();v['aggregation_counts']=c.execute('select aggregation_level,count(*) from '+q(name)+' group by 1 order by 1').fetchall();v.update(receipt=rec,api_stats=stats,api_sample=sample,source_metadata=d)
  metadata(c,name,v['rows'],f['url'],'Exact DME category only; overlapping geography levels and suppression descriptors retained');c.execute('checkpoint');dump(receipt,v);results.append(v);print('PASS',name,v['rows'],flush=True)
 c.close();dump(root/'VALIDATED.json',dict(status='passed; public-client and publication gates pending',tables=results,database_sha256=sha(root/'market.duckdb'),scope='Complete Durable Medical Equipment category from current State/County and CBSA distributions; source-specific periods and geography universes retained, not detailed 2025 utilization'))
if __name__=='__main__':directory();market()
