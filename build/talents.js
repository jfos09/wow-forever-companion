// ---------- talents (v2: multi-tree, keys "Tree:Talent") ----------
const TS=()=>D.TREES[S.ch].trees;
const ALLT=()=>TS().flatMap(tr=>tr.talents.map(t=>({...t,tree:tr.name,key:tr.name+":"+t.n})));
const findT=k=>ALLT().find(t=>t.key===k);
const CAP=51;
function budget(){return C().plan60?CAP:Math.max(0,Math.min(CAP,N()-9))}
function tpts(tal){tal=tal||C().talents;return Object.values(tal).reduce((a,b)=>a+b,0)}
function treePts(tree,tal){tal=tal||C().talents;let s=0;for(const k in tal)if(k.startsWith(tree+":"))s+=tal[k];return s}
function rowPts(t,tal){tal=tal||C().talents;let s=0;for(const u of ALLT())if(u.tree===t.tree&&u.r<t.r)s+=tal[u.key]||0;return s}
function canAdd(t){const cur=C().talents[t.key]||0;if(cur>=t.max)return"Max rank";if(!C().plan60&&N()<10)return"Talents start at level 10";if(tpts()>=budget())return C().plan60?"All 51 points spent":"No points left at level "+N();if(rowPts(t)<(t.r-1)*5)return"Needs "+(t.r-1)*5+" points in "+t.tree;if(t.req){const p=findT(t.tree+":"+t.req);if((C().talents[p.key]||0)<p.max)return"Needs "+t.req+" "+p.max+"/"+p.max}return""}
function validBuild(tal){for(const t of ALLT()){const k=tal[t.key]||0;if(!k)continue;if(k>t.max)return t.n+" over max";if(rowPts(t,tal)<(t.r-1)*5)return t.n+": row "+t.r+" not open";if(t.req){const p=findT(t.tree+":"+t.req);if((tal[p.key]||0)<p.max)return t.n+" needs "+t.req}}return""}
function addPt(k){const t=findT(k);const why=canAdd(t);if(why){toast(why);return false}C().talents[k]=(C().talents[k]||0)+1;save();return true}
function rmPt(k){const cur=C().talents[k]||0;if(!cur)return;const nt={...C().talents,[k]:cur-1};if(!nt[k])delete nt[k];if(validBuild(nt)){toast("Other talents depend on this point");return}C().talents=nt;save()}
function rmForce(){const tl=ALLT().filter(t=>C().talents[t.key]).sort((a,b)=>b.r-a.r);const k=tl[0].key;C().talents[k]--;if(!C().talents[k])delete C().talents[k]}
const ICON={Deflection:"🛡",Benediction:"✨",["Improved Judgement"]:"⚖",Conviction:"🎯",["Sanctified Judgement"]:"💧",Vindication:"🗡",["Unyielding Faith"]:"🙏",["Seal of Command"]:"⚜",["Pursuit of Justice"]:"👢",["Eye for an Eye"]:"👁",["Sacred Arbiter"]:"🔨",["Two-Handed Weapon Specialization"]:"⚔",["Turn Evil"]:"☀",Repentance:"💫",Vengeance:"🔥",["Champion of the Light"]:"🌟",["Unsealed Wrath"]:"⚡",["Improved Heroic Strike"]:"🪓",["Improved Rend"]:"🩸",["Improved Charge"]:"🐂",["Improved Tactical Mastery"]:"♟",["Improved Overpower"]:"💥",["Anger Management"]:"😤",["Deep Wounds"]:"🩹",["Spearing Strike"]:"🔱",Impale:"📌",Bloodthrill:"🫀",["Sweeping Strikes"]:"🌀",Weaponmaster:"🏆",["Improved Slam"]:"🔨",["Improved Hamstring"]:"⛓",["Mortal Strike"]:"☠",
["Spiritual Focus"]:"🧘",["Divine Strength"]:"💪",["Healing Light"]:"💛",Reverence:"🕯",["Improved Seals"]:"⚜",["Purifying Power"]:"🫧",["Divine Favor"]:"🌞",Illumination:"💡",["Holy Conduit"]:"🔆",["Divine Precision"]:"🎯",["Infusion of Light"]:"🌅",["Oath of Light"]:"📜",["Consecrated Ground"]:"⛪",["Holy Shock"]:"⚡",["Boundless Light"]:"🌈",["Holy Power"]:"✴",["Light's Vigil"]:"🔦",
["Divine Intellect"]:"🧠",Redoubt:"🧱",Precision:"🎯",["Guardian's Favor"]:"🤲",["Sacred Duty"]:"🎖",["Templar's Bulwark"]:"🏰",["Improved Hammer of Justice"]:"🔨",["Shield Specialization"]:"🛡",Toughness:"🪨",["Swift Judgement"]:"⚖",["Improved Righteous Fury"]:"😠",Anticipation:"👀",Stoicism:"🗿",["Holy Shield"]:"🔰",Reckoning:"⚔",["Iron Creed"]:"⛓",Shieldsworn:"🛡"};
const STL={new:"N",changed:"C",moved:"M"};
let play=null;
function treeHTML(tr){let nodes="";for(const t0 of tr.talents){const t={...t0,tree:tr.name,key:tr.name+":"+t0.n};const k=C().talents[t.key]||0;const cls=k>=t.max?"max":k>0?"some":!canAdd(t)?"":"avail";
 nodes+=`<div class="node ${cls}" data-t="${esc(t.key)}" style="grid-row:${t.r};grid-column:${t.c}" tabindex="0" aria-label="${esc(t.n)} ${k} of ${t.max}"><span class="ico">${ICON[t.n]||"◆"}</span><span class="rk">${k}/${t.max}</span>${STL[t.st]?`<span class="tag">${STL[t.st]}</span>`:""}</div>`}
 let arrows="";for(const t of tr.talents)if(t.req){const p=tr.talents.find(x=>x.n===t.req);const ok=(C().talents[tr.name+":"+p.n]||0)>=p.max;const x1=(p.c-.5)*25,y1=(p.r-.5)/7*100,x2=(t.c-.5)*25,y2=(t.r-.5)/7*100;arrows+=`<line x1="${x1}%" y1="${y1}%" x2="${x2}%" y2="${y2}%" stroke="${ok?"#f0c75e":"#5e6b78"}" stroke-width="3" stroke-linecap="round" opacity=".8"/>`}
 const tp=treePts(tr.name);const nextRow=Math.min(7,Math.floor(tp/5)+2);
 return `<div class="tree" data-tree="${esc(tr.name)}"><div class="treehead"><b>${tr.name}</b><span>${tp} pts${tp<30?` · row ${nextRow} at ${(nextRow-1)*5}`:""} <button class="mini" data-treset="${esc(tr.name)}" title="Reset ${esc(tr.name)}">↺</button></span></div><div class="tgrid"><svg>${arrows}</svg>${nodes}</div></div>`}
function splitStr(){return TS().map(tr=>treePts(tr.name)).join("/")}
function orderHTML(){const o=D.ORDER[S.ch];return o.map(x=>`<div class="${x.lv<N()?"done":x.lv===N()?"cur":"fut"}"><span>Lv ${x.lv}</span><span>${esc(x.t.split(":")[1])} <i class="${x.src}">${x.src==="tf"?"Talents Forever":"my choice"}</i>${TS().length>1?`<small style="color:var(--muted)"> · ${esc(x.t.split(":")[0])}</small>`:""}</span></div>`).join("")}
function applyOrder(upTo){const t={};for(const x of D.ORDER[S.ch])if(x.lv<=upTo)t[x.t]=(t[x.t]||0)+1;C().talents=t;save()}
function togglePlay(){if(play){clearInterval(play);play=null;render();return}C().talents={};C().plan60=false;const o=D.ORDER[S.ch];const end=o[o.length-1].lv;if(N()<end)C().level=Math.max(N(),10);let i=0;
 play=setInterval(()=>{if(i>=o.length){clearInterval(play);play=null;save();render();toast("Order played to level "+end);return}const x=o[i++];if(C().level<x.lv)C().level=x.lv;C().talents[x.t]=(C().talents[x.t]||0)+1;render();const el=document.querySelector(`.node[data-t="${CSS.escape(x.t)}"]`);el&&el.classList.add("pulse")},o.length>40?200:320);render()}
// Talents Forever URL: https://talentsforever.com/<class>/<level>/<tree1>-<tree2>-<tree3>[-<extra>]
function parseTFUrl(u){const m=String(u).trim().match(/talentsforever\.com\/([a-z]+)\/(\d+)\/([0-9-]+)/i)||String(u).trim().match(/^\/?([a-z]+)\/(\d+)\/([0-9-]+)$/i);if(!m)throw new Error("Not a Talents Forever build link");
 const cls=m[1].toLowerCase(),lvl=+m[2],segs=m[3].split("-");const ch=cls==="paladin"?"pal":cls==="warrior"?"war":null;if(!ch)throw new Error("Only Paladin and Warrior builds are supported, not "+cls);
 const trees=D.TREES[ch].trees;const tal={};const warn=[];
 const allNames=ch==="war"?["Arms","Fury","Protection"]:["Holy","Protection","Retribution"];
 segs.slice(0,3).forEach((seg,i)=>{const tr=trees.find(t=>t.urlIndex===i);if(!tr){if(/[1-9]/.test(seg))warn.push(allNames[i]+" points ignored (tree not in this app)");return}
  [...seg].forEach((d,j)=>{const n=+d;if(!n)return;const t=tr.talents[j];if(!t)throw new Error(tr.name+" has no talent #"+(j+1));if(n>t.max)throw new Error(t.n+" "+n+"/"+t.max+" is over max");tal[tr.name+":"+t.n]=n})});
 return{ch,level:lvl,talents:tal,extra:segs.slice(3).join("-"),warn}}
function tfUrl(ch){ch=ch||S.ch;const c=S.chars[ch];const all=ch==="war"?["Arms","Fury","Protection"]:["Holy","Protection","Retribution"];const trees=D.TREES[ch].trees;
 const segs=all.map((nm,i)=>{const tr=trees.find(t=>t.urlIndex===i);if(!tr)return"";return tr.talents.map(t=>c.talents[nm+":"+t.n]||0).join("").replace(/0+$/,"")});
 while(segs.length&&segs[segs.length-1]==="")segs.pop();const lv=c.plan60?60:c.level;return`https://talentsforever.com/${D.TREES[ch].cls}/${lv}/${segs.join("-")}${c.tfExtra?"-"+c.tfExtra:""}`}
function importTF(u){try{const r=parseTFUrl(u);S.ch=r.ch;const c=S.chars[r.ch];c.talents=r.talents;c.plan60=true;c.tfExtra=r.extra||"";const bad=validBuild(c.talents);save();render();toast(bad?"Imported, but: "+bad:`Imported ${splitStr()} build`+(r.warn.length?" ("+r.warn.join("; ")+")":""))}catch(e){toast("Couldn't import: "+e.message)}}
function loadTarget(){const tg=D.TARGET[S.ch];if(!tg)return;const r=parseTFUrl(tg.url);C().talents=r.talents;C().plan60=true;C().tfExtra=r.extra;C().target=tg.url;save();render();toast("Loaded "+tg.name)}
