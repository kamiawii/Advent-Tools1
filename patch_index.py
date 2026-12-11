#!/usr/bin/env python3
from pathlib import Path
import sys
p=Path(sys.argv[1]); s=p.read_text(encoding='utf-8')
old='<div class="tabs"><button id="h0" class="on" onclick="hTab(0)">English</button><button id="h1" onclick="hTab(1)">Songs of Worship</button><button id="h2" onclick="hTab(2)">Swahili</button><button id="h3" onclick="hTab(3)">★</button></div>'
new='<div class="tabs"><button id="h0" class="on" onclick="hTab(0)">English</button><button id="h1" onclick="hTab(1)">Songs of Worship</button><button id="h2" onclick="hTab(2)">Campus Melodies</button><button id="h3" onclick="hTab(3)">Swahili</button><button id="h4" onclick="hTab(4)">★</button></div>'
if old not in s: raise SystemExit('Could not find hymnal tabs to patch')
s=s.replace(old,new)
s=s.replace('[0,1,2,3].forEach(j=>$("#h"+j).classList.toggle("on",j==i))','[0,1,2,3,4].forEach(j=>$("#h"+j).classList.toggle("on",j==i))')
s=s.replace('hb==3?favList()','hb==4?favList()').replace('hb==3?`<span>','hb==4?`<span>').replace('hb==3?"No favourites yet. Open a hymn and tap the star."','hb==4?"No favourites yet. Open a hymn and tap the star."')
needle='let HF=st.get("hf",{}),hk="";'
insert="let HF=st.get('hf',{}),hk='';\nif(!st.get('hf_campus_migrated')){const moved={};Object.keys(HF).forEach(k=>{const a=k.split('|').map(Number);if(a[0]>=2)a[0]++;moved[a[0]+'|'+a[1]]=HF[k]});HF=moved;st.set('hf',HF);st.set('hf_campus_migrated',1)}"
if needle not in s: raise SystemExit('Could not find favourites state to migrate')
s=s.replace(needle,insert)
p.write_text(s,encoding='utf-8')
