"""Fills shopify-theme/tools/copy.json from StefanBrain's copy (copy/01-stefanbrain-page-copy.md + copy/02 labels)."""
import json,re
t=open('copy/01-stefanbrain-page-copy.md').read()
def sec(a,b=None):
    i=t.index(a); j=t.index(b,i) if b else len(t); return t[i:j]
def val(s,label): return re.search(re.escape(label)+r"[^\n]*?\*\*\s*(.+)",s).group(1).strip()
def clean(x): return re.sub(r"\s*\*\(\d+/\d+( chars)?\)\*","",x).strip()
c=json.load(open('shopify-theme/tools/copy.json'))
s1=sec('## 1.','## 2.'); s2=sec('## 2.','## 3.'); s4=sec('## 4.','## 5.'); s5=sec('## 5.','## 6.'); s6=sec('## 6.','## 7.'); s7=sec('## 7.','## 8.'); s8=sec('## 8.','## 9.'); s9=sec('## 9.','## 10.'); s10=sec('## 10.','## 11.'); s11=sec('## 11.','## 12.'); s12=sec('## 12.','## 13.'); s13=sec('## 13.','## 14.'); s14=sec('## 14.','## 15.')
c['header']={'announcement':val(s1,'**Copy'),'nav_label':'Shop All Kits'}
c['hero']={'heading':val(s13,'**Heading'),'sub':val(s13,'**Sub-Line'),'button':val(s13,'**Button')}
b=c['buybox']
b['offer_strip']=val(s2,'**2f.'); b['sub_line']=val(s2,'**2a.'); b['atc']=val(s2,'**2c.'); b['stock']=val(s2,'**2d.'); b['guarantee_line']=val(s2,'**2e.')
b['chips']=[{'label':l,'value':val(s2,'**'+k)} for l,k in (('Skill level','Skill level'),('Time','Time'),('Finished size','Finished size'))]
g=sec('**2g.','**2h.'); b['bullets']=[m.strip() for m in re.findall(r"\d\. \*\*\([^)]*\):\*\*\s*(.+)",g)]
h=sec('**2h.','## 3.')
parts=re.split(r"\n  \d\. \*\*(.+?)\*\*\n",h)[1:]
acc=[]
for title,body,icon in zip(parts[0::2],parts[1::2],('box','truck','shield')):
    lines=[l.strip() for l in body.strip().split('\n')]
    out=[];
    for l in lines: out.append(l if l.startswith('- ') else l)
    txt='\n'.join(out); txt=re.sub(r"\n(- )",r"\n\1",txt)
    txt=txt.replace(':\n- ',':\n\n- ')
    acc.append({'title':title,'icon':icon,'body':txt})
b['accordions']=acc
b.update(offer_pill='Save $10',sold_out='Sold Out',added='Added to Cart!',error='Could not add this kit right now. Please refresh and try again.',description_heading='About This Design',sticky_button=val(s10,'**Button'),rating_line='',pay_alt='')
c['why']['heading']=val(s4,'**Heading'); ti=re.findall(r"\d\. \*\*Title[^:]*:\*\*\s*(.+)",s4); bo=re.findall(r"\*\*Body[^:]*:\*\*\s*(.+)",s4)
c['why']['blocks']=[{'icon':i,'title':a.strip(),'body':x.strip()} for i,a,x in zip(['🌙','🧶','↩️','🎁'],ti,bo)]
c['how']['heading']=val(s5,'**Heading'); ti=re.findall(r"\d\. \*\*Title[^:]*:\*\*\s*(.+)",s5); li=re.findall(r"\*\*Line[^:]*:\*\*\s*(.+)",s5)
c['how']['steps']=[{'title':re.sub(r"^\d\.\s*","",a.strip()),'line':x.strip()} for a,x in zip(ti,li)]
c['reviews'].update(heading=val(s6,'**Heading'),empty=val(s6,'**Empty-State'),rating_line='',cards=[])
c['guarantee']={'heading':val(s7,'**Heading'),'body':val(s7,'**Body')}
c['faq']={'heading':val(s8,'**Heading'),'items':[{'q':q.strip(),'a':a.strip()} for q,a in re.findall(r"\d\. \*\*(.+?)\*\*\n\s+- \*\*Answer[^:]*:\*\*\s*(.+)",s8)]}
c['designs']={'heading_product':val(s9,'**Heading'),'heading_home':'Pick Your Design','add':'+ Quick Add','view_all':'See All 20 Designs'}
c['collection']={'empty':'No kits match that right now. Try clearing your filters to see all 20 designs.'}
bold=lambda x: x.replace('[count]','<strong>[count]</strong>')
c['cart']={'title':val(s11,'**Title'),'empty':val(s11,'**Empty Cart'),'remove_label':'Remove','msg_before':bold(val(s11,'**Milestone 1 Progress')),'msg_between':bold(val(s11,'**Milestone 2 Progress')),'msg_after':'Unlocked: Free Shipping + your 3rd kit FREE!','label_1':val(s11,'**Milestone 1 Label'),'label_2':val(s11,'**Milestone 2 Label'),'upsell_heading':'More Designs to Mix & Match','upsell_add':'+ Add Kit','total_label':'Estimated Total','save_prefix':'You save','checkout':val(s11,'**Checkout'),'guarantee_line':val(s11,'**Guarantee Line')}
c['footer']={'blurb':val(s12,'**Brand Blurb'),'links_heading':'Shop & Support','newsletter_heading':val(s12,'**Newsletter Heading'),'newsletter_line':val(s12,'**Newsletter Line'),'newsletter_placeholder':'Your email address','newsletter_button':'Sign Up','newsletter_success':'You are in! Watch your inbox for new kit releases and cosy weekend ideas.','newsletter_error':'That email does not look right. Please check for typos and try again.'}
I='shopify://shop_images/'
c['images']={'hero_desktop':I+'punch-hero-desktop.jpg','hero_mobile':I+'punch-hero-mobile.jpg','why':I+'punch-s-relax.jpg','how_1':I+'punch-s-hands-thread.jpg','how_2':I+'punch-s-hands-punch.jpg','how_3':I+'punch-s-hands-hang.jpg','guarantee':'','pay_banner':''}
c['seo']={'title':val(s14,'**Page Title'),'description':val(s14,'**Meta Description')}
json.dump(c,open('shopify-theme/tools/copy.json','w'),indent=1,ensure_ascii=False)
print(json.dumps({k:c[k] for k in ('header','hero')},ensure_ascii=False)); print(b['chips'],b['bullets']); print(acc[0]['body'][:400]); print(c['faq']['items'][7]); print(c['how']['steps'],c['why']['blocks'][2])
