from pathlib import Path
import json,csv,sys,shutil
from collections import Counter
import argparse
p=argparse.ArgumentParser(description="从已人工审阅的 verified.json 刷新图册与缺口表。可额外导出 CSV。")
p.add_argument("--export",type=Path,help="CSV 与独立网页的输出文件夹")
base=p.parse_args().export
if base:base.mkdir(parents=True,exist_ok=True)
root=Path(__file__).resolve().parents[1]
sys.dont_write_bytecode=True
from find_fx import audit
d=json.loads((root/'assets/verified.json').read_text(encoding='utf8'));C=d['categories'];R=d['records'];target=d['target']
n=audit(d)
data=json.dumps(d,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
template=(root/'assets/atlas.html').read_text(encoding='utf8')
tag='<script type="application/json" id="catalog">'
before,mid=template.split(tag)
previous,after=mid.split('</script>',1)
html=before+tag+data+'</script>'+after
(root/'assets/atlas.html').write_text(html,encoding='utf8')
if base:shutil.copyfile(root/'assets/atlas.html',base/'AAA-VFX-Verified.html')
gap=sum(max(0,target-n[c['id']]) for c in C)
md=['# 手绘特效原作索引 · 逐类缺口','',f'截至 {d["edition"]}，{len(C)} 类，每类 {target} 件。署名基准 {sum(n.values())} 件，覆盖 {len(n)} 类，达标 {sum(x>=target for x in n.values())} 类，逐类尚缺 {gap} 件。','', '编号可在[图册](../assets/atlas.html)检索。零表示没有合格基准。其他笔记只供局部对照，不计件。具体取舍见[实证对照](contrast.md)。','', '|编号|类目|署名基准|缺口|基准编号|同图细读|旁证|像素|','|---|---|---:|---:|---|---:|---:|---:|']
import io
def safe(v):
 return "'"+v if isinstance(v,str) and v.lstrip().startswith(('=', '+', '-', '@')) else v
with ((base/'AAA-VFX-84.csv').open('w',encoding='utf-8-sig',newline='') if base else io.StringIO()) as f:
 w=csv.writer(f);w.writerow(['序号','大类','细类','每类要求','署名基准','尚缺','基准编号','同图细读','旁证','像素','归类依据'])
 for c in C:
  i=c['id'];rr=[r for r in R if r['cat']==i];ids=' '.join(r['id'] for r in rr if r['tier']=='基准');other=[sum(r['tier']==t for r in rr) for t in ['同图细读','旁证','像素']];missing=max(0,target-n[i])
  w.writerow([i,c['family'],c['name'],target,n[i],missing,ids,*other,c["criterion"]]);md.append('|'+ '|'.join(map(str,[f'{i:02}',c['family']+' · '+c['name'],n[i],missing,ids or '—',*other]))+'|')
md+=['','## 逐类纳入条件','','这些是本库的归类判断，不是作者语录或作品样本。','']+[f"- **{c['id']:02} {c['name']}**　{c['criterion']}" for c in C]
(root/'references/types.md').write_text('\n'.join(md)+'\n',encoding='utf8')
with ((base/'AAA-VFX-Notes.csv').open('w',encoding='utf-8-sig',newline='') if base else io.StringIO()) as f:
 w=csv.writer(f);w.writerow(['编号','计数层','计入目标','类别','媒介','署名','作品','位置','作者说明摘要','可见关系','建议画法','设计判断','限制','作品页','原预览','署名依据','总帧数','零基抽帧','媒体指纹'])
 for r in R:w.writerow([r['id'],r['tier'],int(r['tier']=='基准'),C[r['cat']-1]['name'],*[safe(r[k]) for k in ['medium','author','title','at','statement','seen','method','reason','qualification','source','preview','credit','frames','sampled','sha256']]])
print('published',len(R),len(n),gap)
