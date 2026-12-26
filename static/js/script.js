const SEQ = ["abcdefghijklmnopqrstuvwxyz","0123456789","qwertyuiop","asdfghjkl","zxcvbnm"];
function patterns(pw){
  const low = pw.toLowerCase(), found = new Set(), covered = new Set();
  const mark = (a,b,name) => { found.add(name); for(let i=a;i<b;i++) covered.add(i); };
  for(const s of SEQ) for(let i=0;i<=low.length-4;i++)
    if(s.includes(low.slice(i,i+4))) mark(i,i+4,"Predictable sequence");
  for(const m of low.matchAll(/(.)\1{3,}|(.{3,}?)\2+/g))
    mark(m.index, m.index+m[0].length, "Repeated characters or words");
  if(pw.length>=15 && covered.size < 0.4*pw.length) return [];
  return [...found];
}
function analyze(pw){
  const length = [...pw].length;
  const c = {Uppercase:/\p{Lu}/u.test(pw), Lowercase:/\p{Ll}/u.test(pw), Numbers:/\p{Nd}/u.test(pw), "Special characters":/[^\p{L}\p{N}]/u.test(pw)};
  const common = COMMON.has(pw.toLowerCase()), found = patterns(pw);
  let score = Math.min(length*4,60) + 10*Object.values(c).filter(Boolean).length;
  if(found.length) score -= 30;
  if(length<8) score = Math.min(score,30);
  if(common) score = 5;
  score = Math.max(0, Math.min(score,100));
  const rating = score>=70 && length>=12 && !found.length ? "Strong" : score>=40 ? "Medium" : "Weak";
  const tips = [];
  if(length<12) tips.push("Use a longer password or passphrase.");
  if(common) tips.push("Avoid commonly used passwords.");
  if(found.includes("Predictable sequence")) tips.push("Avoid sequential numbers or letters.");
  if(found.includes("Repeated characters or words")) tips.push("Avoid predictable repetitions.");
  return {length,c,common,found,score,rating,tips};
}
const $ = id => document.getElementById(id);
const list = (el,items) => el.replaceChildren(...items.map(t => Object.assign(document.createElement("li"),{textContent:t})));
function render(){
  const pw = $("pw").value;
  if(!pw || [...pw].length>128){
    $("rating").textContent = pw ? "Too long: use 128 characters or fewer." : "";
    $("fill").style.width = 0; list($("details"),[]); list($("tips"),[]); return null;
  }
  const r = analyze(pw);
  $("fill").style.width = r.score+"%";
  $("fill").style.background = {Weak:"#c0392b",Medium:"#d68910",Strong:"#1e8449"}[r.rating];
  $("rating").textContent = `Password strength: ${r.rating} (${r.score}/100)`;
  list($("details"), [`Length: ${r.length}`, ...Object.entries(r.c).map(([k,v])=>`${k}: ${v?"Yes":"No"}`),
    `Common password check: ${r.common?"Failed":"Passed"}`, `Predictable patterns: ${r.found.join(", ")||"None found"}`]);
  list($("tips"), r.tips);
  return r;
}
$("pw").addEventListener("input", render);
$("toggle").onclick = () => { const show = $("pw").type==="password"; $("pw").type = show?"text":"password"; $("toggle").textContent = show?"Hide":"Show"; };
$("check").onclick = () => {
  const r = render();
  if(!r){ if(!$("pw").value) $("rating").textContent = "Please enter a password."; return; }
  fetch("/history",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({rating:r.rating,score:r.score,length:r.length})});
};
$("gen").onclick = () => {
  const a = "ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnpqrstuvwxyz23456789!@#$%&*?";
  $("pw").value = Array.from(crypto.getRandomValues(new Uint32Array(16)), n => a[n % a.length]).join("");
  render();
};
