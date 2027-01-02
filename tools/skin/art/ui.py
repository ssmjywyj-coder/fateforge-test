# 단추·창틀·아이콘 그림 (SVG → 크로미움으로 찍기) — python3 ui.py <나올 폴더> [이름]
import sys,os,math
from playwright.sync_api import sync_playwright
O=sys.argv[1];PICK=sys.argv[2] if len(sys.argv)>2 else '';os.makedirs(O,exist_ok=True)
DEF='''<defs>
<linearGradient id="st" x2="0" y2="1"><stop stop-color="#f4f9ff"/><stop offset=".45" stop-color="#9db4d6"/><stop offset=".55" stop-color="#5e76a3"/><stop offset="1" stop-color="#c3d6f2"/></linearGradient>
<linearGradient id="ed" x2="0" y2="1"><stop stop-color="#d8ecff"/><stop offset=".5" stop-color="#5f86c4"/><stop offset="1" stop-color="#9cc4f2"/></linearGradient>
<linearGradient id="eo" x2="0" y2="1"><stop stop-color="#fff0cf"/><stop offset=".5" stop-color="#ffab52"/><stop offset="1" stop-color="#ffd9a0"/></linearGradient>
<linearGradient id="er" x2="0" y2="1"><stop stop-color="#ffd0d4"/><stop offset=".5" stop-color="#d8485c"/><stop offset="1" stop-color="#ff9ca8"/></linearGradient>
<linearGradient id="nv" x2="0" y2="1"><stop stop-color="#1e2c58"/><stop offset=".5" stop-color="#111a3a"/><stop offset="1" stop-color="#1a2750"/></linearGradient>
<linearGradient id="or" x2="0" y2="1"><stop stop-color="#ff9a3a"/><stop offset=".48" stop-color="#ec5f16"/><stop offset=".52" stop-color="#cf4408"/><stop offset="1" stop-color="#ff7f2c"/></linearGradient>
<linearGradient id="rd" x2="0" y2="1"><stop stop-color="#8c2038"/><stop offset=".5" stop-color="#5a1024"/><stop offset="1" stop-color="#7c1c34"/></linearGradient>
<linearGradient id="hx" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#33446e"/><stop offset=".5" stop-color="#1a2444"/><stop offset="1" stop-color="#0e1530"/></linearGradient>
<radialGradient id="sun"><stop stop-color="#fffbe8"/><stop offset=".4" stop-color="#ffd25c"/><stop offset="1" stop-color="#ff7a1c"/></radialGradient>
<radialGradient id="orb" cx=".38" cy=".32"><stop stop-color="#fff3d0"/><stop offset=".4" stop-color="#ffa040"/><stop offset="1" stop-color="#b02c0c"/></radialGradient>
<filter id="gl" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="3.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="gs" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="1.6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="sh" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="2.5" stdDeviation="2" flood-color="#000716" flood-opacity=".75"/></filter>
<pattern id="ln" width="6" height="6" patternUnits="userSpaceOnUse"><path d="M0 0H6" stroke="#9cc8ff" stroke-opacity=".10"/></pattern>
<pattern id="hp" width="26" height="45" patternUnits="userSpaceOnUse"><path d="M13 0V8L26 15.5V30L13 37.5V45M13 8L0 15.5V30L13 37.5" fill="none" stroke="#bfe0ff" stroke-opacity=".13"/></pattern></defs>'''
S='stroke="#0c1430" stroke-width="2.4" stroke-linejoin="round" '
# ── 아이콘 (0~100 칸) ──
def G(c):return f'fill="none" stroke="{c}" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round" filter="url(#gl)"'
def W(c):return 'fill="none" stroke="#fff" stroke-opacity=".85" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"'
RP={'guard':('#4cc4ff','M50 12L82 26V52C82 70 68 82 50 90C32 82 18 70 18 52V26Z M50 30L66 39V57L50 66L34 57V39Z'),
'archer':('#7dff9c','M50 22A28 28 0 1 0 50.1 22 M50 8V34M50 66V92M8 50H34M66 50H92 M50 45V55M45 50H55'),
'mage':('#ff8c3c','M50 34A16 16 0 1 0 50.1 34 M15 64A39 13 -22 1 0 85 36A39 13 -22 1 0 15 64'),
'rogue':('#cf8cff','M50 10L88 84L62 70L50 88L38 70L12 84Z M50 30V64'),
'cleric':('#ffdc6c','M40 14H60V40H86V60H60V86H40V60H14V40H40Z M50 40V60M40 50H60'),
'storm':('#6ce8ff','M58 8L26 54H47L39 92L74 42H53Z')}
def rune(k):c,d=RP[k];return f'<path d="{d}" {G(c)}/><path d="{d}" {W(c)}/>'
def special(k):
    if k=='bomb':return f'<g transform="rotate(38 50 50)"><path d="M50 6C62 18 64 34 64 46V72H36V46C36 34 38 18 50 6Z" fill="url(#st)" {S}/><path d="M36 30H64" stroke="#e4502c" stroke-width="7"/><path d="M36 58L22 78V84L36 76ZM64 58L78 78V84L64 76Z" fill="#e4502c" {S}/><path d="M41 74H59L50 98Z" fill="url(#sun)" filter="url(#gl)"/><circle cx="50" cy="46" r="5" fill="#6fdcff" {S}/></g>'
    if k=='heal':return f'<path d="M40 16H60V40H84V60H60V84H40V60H16V40H40Z" fill="#23b888" stroke="#a8ffe0" stroke-width="3" filter="url(#gl)"/><g transform="rotate(45 50 50)"><path d="M44 34C34 30 32 16 41 9V22H59V9C68 16 66 30 56 34V84A6 6 0 0 1 44 84Z" fill="url(#st)" {S}/></g>'
    if k=='skull':return f'<path d="M50 8L94 84H6Z" fill="#3c1020" stroke="#ff5470" stroke-width="6" stroke-linejoin="round" filter="url(#gl)"/><path d="M50 30C60 42 66 50 63 62C61 72 55 76 50 76C42 76 36 70 37 60C38 54 42 52 43 46C47 50 48 42 50 30Z" fill="url(#orb)" filter="url(#gs)"/><path d="M50 52C55 58 56 62 54 67C52 71 47 71 46 66C45 61 49 59 50 52Z" fill="#fff3c8"/>'
    return '<g filter="url(#gl)"><path d="M50 2L57 40L92 18L63 48L98 56L62 60L78 94L50 68L22 94L38 60L2 56L37 48L8 18L43 40Z" fill="url(#sun)"/></g><circle cx="50" cy="52" r="13" fill="#fffdf0" filter="url(#gl)"/><ellipse cx="50" cy="52" rx="40" ry="12" transform="rotate(-20 50 52)" fill="none" stroke="#7fe0ff" stroke-width="3"/>'
def item(k):
    L='#59d0ff';T='#2f5cc0'
    return {
'home':f'<path d="M8 62L20 50H34V36H44V22H56V36H66V50H80L92 62L84 76H16Z" fill="url(#st)" {S}/><path d="M16 76H84L74 88H26Z" fill="{T}" {S}/><path d="M50 22V10M38 10Q50 -2 62 10" fill="none" stroke="#cfe4ff" stroke-width="3.5"/><path d="M24 60H76" stroke="{L}" stroke-width="4" stroke-dasharray="5 5" filter="url(#gs)"/><path d="M46 30H54" stroke="#ffb45c" stroke-width="5"/>',
'heroes':f'<path d="M50 6L60 40L92 70V82L62 74L58 88H42L38 74L8 82V70L40 40Z" fill="url(#st)" {S}/><path d="M50 6L60 40V72H40V40Z" fill="{T}" {S}/><path d="M50 30L55 46V54H45V46Z" fill="{L}" filter="url(#gs)"/><path d="M43 90H48M52 90H57" stroke="#ff9a3c" stroke-width="7" filter="url(#gl)"/>',
'forge':f'<path d="M12 46H88L80 62H62V74H76V88H24V74H38V62H20Z" fill="url(#st)" {S}/><path d="M38 62H62V74H38Z" fill="{T}"/><circle cx="50" cy="28" r="12" fill="url(#orb)" filter="url(#gl)"/><ellipse cx="50" cy="28" rx="24" ry="7" fill="none" stroke="{L}" stroke-width="3" filter="url(#gs)"/><path d="M26 54H44M56 54H74" stroke="{L}" stroke-width="4"/>',
'codex':f'<rect x="16" y="8" width="68" height="84" rx="9" fill="url(#st)" {S}/><rect x="24" y="17" width="52" height="62" rx="4" fill="#0e1c46"/><path d="M50 24L55 42L70 56V62L55 58H45L30 62V56L45 42Z" fill="{L}" filter="url(#gs)"/><path d="M30 70H70" stroke="#ffb45c" stroke-width="3.5"/><circle cx="50" cy="85.5" r="3.4" fill="{T}"/>',
'coin':''.join(f'<g transform="translate({x} {y})"><path d="M-17 -9H17L24 0L17 9H-17L-24 0Z" fill="url(#eo)" {S}/><path d="M-10 -3.5H10L13 0L10 3.5H-10L-13 0Z" fill="#c8541c"/></g>' for x,y in[(38,78),(36,62),(40,46),(66,74),(64,58),(54,26)]),
'supply':f'<path d="M12 32L26 16H74L88 32V84H12Z" fill="{T}" {S}/><path d="M12 32H88V46H12Z" fill="url(#st)" {S}/><path d="M26 46V84M74 46V84" stroke="#0c1430" stroke-width="3"/><path d="M30 20H70" stroke="#9cc8ff" stroke-width="2.5"/><rect x="40" y="38" width="20" height="24" rx="4" fill="#0e1c46" {S}/><path d="M50 43V57M43 50H57" stroke="#ffb45c" stroke-width="4.5" filter="url(#gs)"/>',
'rune':f'<path d="M30 10H70L94 50L70 90H30L6 50Z" fill="url(#hx)" stroke="url(#ed)" stroke-width="6"/><path d="M50 26L70 50L50 74L30 50Z" fill="{L}" fill-opacity=".35" stroke="{L}" stroke-width="5" filter="url(#gl)"/><circle cx="50" cy="50" r="6" fill="#fff"/>',
'trophy':f'<path d="M30 6H44L54 36H40Z M70 6H56L46 36H60Z" fill="{T}" {S}/><circle cx="50" cy="62" r="30" fill="url(#eo)" {S}/><circle cx="50" cy="62" r="21" fill="#16245a"/><path d="M50 44L55 57L68 58L58 66L62 80L50 72L38 80L42 66L32 58L45 57Z" fill="#ffd98c" filter="url(#gs)"/>',
'wall':f'<path d="M50 6L90 22V50C90 72 72 86 50 95C28 86 10 72 10 50V22Z" fill="url(#st)" {S}/><path d="M50 15L82 28V50C82 67 68 78 50 86C32 78 18 67 18 50V28Z" fill="#142256"/><path d="M26 54L36 46H44V36H56V46H64L74 54L68 64H32Z" fill="{L}" filter="url(#gs)"/>',
'sword':f'<g transform="rotate(-38 50 50)"><rect x="42" y="2" width="6" height="58" fill="url(#st)" {S}/><rect x="53" y="2" width="6" height="58" fill="url(#st)" {S}/><rect x="36" y="54" width="29" height="30" rx="5" fill="{T}" {S}/><path d="M42 64H59" stroke="{L}" stroke-width="5" filter="url(#gs)"/><circle cx="50" cy="90" r="8" fill="url(#st)" {S}/><path d="M50.5 4V50" stroke="#ffae54" stroke-width="2.5" filter="url(#gl)"/></g>',
'map':f'<rect x="8" y="16" width="84" height="68" rx="8" fill="#10205a" stroke="url(#ed)" stroke-width="5"/><path d="M20 66L36 38L56 54L78 30" fill="none" stroke="{L}" stroke-width="3" stroke-dasharray="5 4"/><circle cx="20" cy="66" r="5" fill="#fff"/><circle cx="36" cy="38" r="6" fill="#ffae54"/><circle cx="56" cy="54" r="4.5" fill="#cf8cff"/><circle cx="78" cy="30" r="8" fill="url(#sun)" filter="url(#gl)"/>',
'settings':'<path d="M43 6H57L60 20L72 25L84 17L93 28L85 40L88 50L95 60L84 74L72 70L62 78L57 94H43L39 79L28 73L15 78L7 65L16 54L15 42L7 30L18 18L30 25L40 20Z" fill="url(#st)" '+S+f'/><circle cx="50" cy="50" r="18" fill="#10205a" {S}/><circle cx="50" cy="50" r="9" fill="{L}" filter="url(#gl)"/>'}[k]
def mark(i):
    return [special('star'),f'<g transform="rotate(38 50 50)"><path d="M40 40C26 35 24 15 37 6V25H63V6C76 15 74 35 60 40V86A10 10 0 0 1 40 86Z" fill="url(#eo)" {S}/><path d="M50 46V82" stroke="#c8541c" stroke-width="5"/></g>',
f'<rect x="32" y="6" width="36" height="12" rx="4" fill="url(#st)" {S}/><path d="M28 22H72V80A12 12 0 0 1 60 92H40A12 12 0 0 1 28 80Z" fill="#14306c" stroke="url(#ed)" stroke-width="5"/><path d="M34 46C42 40 54 52 66 44V78A8 8 0 0 1 58 86H42A8 8 0 0 1 34 78Z" fill="#6fe4ff" filter="url(#gs)"/><path d="M50 52V76M40 58L60 70M60 58L40 70" stroke="#fff" stroke-width="3"/>',
f'<circle cx="50" cy="50" r="38" fill="none" stroke="url(#ed)" stroke-width="9"/><ellipse cx="50" cy="50" rx="38" ry="13" fill="none" stroke="#ffae54" stroke-width="6" transform="rotate(28 50 50)"/><ellipse cx="50" cy="50" rx="13" ry="38" fill="none" stroke="#6fe4ff" stroke-width="5" transform="rotate(28 50 50)" filter="url(#gs)"/><circle cx="50" cy="50" r="12" fill="url(#st)" {S}/>'][i]
def I(s,x,y,w,h=None):h=h or w;return f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="0 0 100 100" overflow="visible">{s}</svg>'
# ── 판 ──
def plate(x,y,w,h,fill='nv',edge='ed',cut=.28,glow=None,pat=True,notch=False):
    c=h*cut;t=max(3,h*.035)
    def P(i):
        a,b,A,B=x+i,y+i,x+w-i,y+h-i;k=max(2,c-i*.55);return f'M{a+k} {b}H{A-k*.45}L{A} {b+k*.45}V{B-k}L{A-k} {B}H{a+k*.45}L{a} {B-k*.45}V{b+k}Z'
    g=f'<path d="{P(t)}" fill="{glow}" filter="url(#gl)" opacity=".55"/>' if glow else ''
    s=g+f'<path d="{P(t)}" fill="url(#{fill})" stroke="#070c20" stroke-width="{t*2}"/><path d="{P(t)}" fill="url(#{"hp" if pat else "ln"})"/><path d="{P(t)}" fill="none" stroke="url(#{edge})" stroke-width="{t}"/><path d="{P(t*3)}" fill="none" stroke="url(#{edge})" stroke-width="{max(1,t*.3)}" opacity=".55"/>'
    s+=f'<path d="M{x+w*.07+c} {y+t*1.0}h{w*.12}M{x+w*.93-c*1.2} {y+h-t}h-{w*.12}" stroke="{"#fff3da" if edge=="eo" else "#8ae6ff"}" stroke-width="{t*1.9}" filter="url(#gs)"/>';return s
def go(x,y,w,h,icon=None,div=True,fill='or',edge='eo'):
    c=h*.46;t=max(3,h*.032)
    P=lambda i:f'M{x+i*1.5} {y+h/2}L{x+c+i*.4} {y+h*.05+i}H{x+w-c-i*.4}L{x+w-i*1.5} {y+h/2}L{x+w-c-i*.4} {y+h*.95-i}H{x+c+i*.4}Z'
    s=f'<path d="{P(t)}" fill="#ff7a22" filter="url(#gl)" opacity=".6"/><path d="{P(t)}" fill="url(#{fill})" stroke="#1a0804" stroke-width="{t*2.2}"/><path d="{P(t)}" fill="url(#hp)"/><path d="{P(t)}" fill="none" stroke="url(#{edge})" stroke-width="{t}"/><path d="{P(t*3.2)}" fill="none" stroke="#ffe2b4" stroke-width="{t*.3}" opacity=".7"/><path d="M{x+c*.7} {y+h*.5}l{h*.13} -{h*.2}M{x+w-c*.7} {y+h*.5}l-{h*.13} {h*.2}" stroke="#fff0d0" stroke-width="{t*.8}"/><path d="M{x+c+h*.1} {y+h*.15}H{x+w-c-h*.1}L{x+w-c-h*.2} {y+h*.34}H{x+c+h*.2}Z" fill="#fff" opacity=".13"/>'
    if icon:s+=I(icon,x+w*.135,y+h*.21,h*.58)
    if icon and div:s+=f'<path d="M{x+w*.302} {y+h*.25}V{y+h*.75}" stroke="#fff0d0" stroke-width="{max(2,t*.6)}" opacity=".8"/>'
    return s
FI={'assault':'<path d="M10 84L54 40L44 30L92 8L70 56L60 46L16 90Z" fill="url(#st)" stroke="#0c1430" stroke-width="2"/><path d="M8 54L30 34M22 62L36 48M46 92L66 70M38 78L52 64" stroke="#8ae6ff" stroke-width="5" stroke-linecap="round"/>',
'fortress':'<path d="M50 6L88 20V50C88 72 70 86 50 94C30 86 12 72 12 50V20Z" fill="url(#st)" stroke="#0c1430" stroke-width="2"/><path d="M50 18L77 28V50C77 65 65 76 50 82C35 76 23 65 23 50V28Z" fill="#1d2f66"/><path d="M34 56L50 40L66 56M34 42L50 26L66 42" fill="none" stroke="#8ae6ff" stroke-width="5"/>',
'balanced':'<path d="M50 8V84M18 30H82" stroke="url(#ed)" stroke-width="7" stroke-linecap="round"/><path d="M4 58L18 30L32 58A14 9 0 0 1 4 58ZM68 58L82 30L96 58A14 9 0 0 1 68 58Z" fill="url(#st)" stroke="#0c1430" stroke-width="2"/><path d="M30 90H70" stroke="url(#st)" stroke-width="8" stroke-linecap="round"/><circle cx="50" cy="20" r="9" fill="#ffae54"/>'}
def hexa(x,y,w,h,inner='',side=True):
    p=lambda i:f'M{x+i} {y+h*.5}L{x+w*.25+i*.3} {y+i}H{x+w*.75-i*.3}L{x+w-i} {y+h*.5}L{x+w*.75-i*.3} {y+h-i}H{x+w*.25+i*.3}Z';t=h*.035
    return f'<path d="{p(t)}" fill="url(#hx)" stroke="#060a1a" stroke-width="{t*2.2}"/><path d="{p(t)}" fill="url(#hp)"/><path d="{p(t)}" fill="none" stroke="url(#ed)" stroke-width="{t}"/><path d="{p(t*3)}" fill="none" stroke="#8ae6ff" stroke-width="{t*.35}" opacity=".6"/>'+inner
def solid(x,y,w,h,k):
    # 바닥이 있는 모듈 조각 (0~100% 점은 게임의 오려내기 모양과 같아요)
    q=lambda a,b:f'{x+w*a/100} {y+h*b/100}'
    return f'<path d="M{q(0,62)}L{q(16,91)}L{q(26,99)}H{x+w*.8}L{q(92,91)}L{q(100,56)}L{q(75,0)}H{x+w*.27}Z" fill="#0b1230"/><path d="M{q(2,60)}L{q(18,90)}L{q(27,97)}L{q(80,97)}L{q(91,89)}L{q(98,56)}L{q(76,70)}H{x+w*.25}Z" fill="#22356c"/><path d="M{q(25,76)}H{x+w*.76}" stroke="{RP[k][0]}" stroke-width="2.5" filter="url(#gs)"/><path d="M{q(2,54)}L{q(27,2)}H{x+w*.74}L{q(98,52)}L{q(77,72)}H{x+w*.24}Z" fill="url(#hx)" stroke="url(#ed)" stroke-width="3.2"/>'+I(rune(k),x+w*.29,y+h*.07,w*.42,h*.60)
TXT='font-family="AstraT,Do Hyeon,Noto Sans CJK KR" text-anchor="middle"'
def crest(w,h,t,fam,size,sub=None,sp=0):
    ic=item('heroes');y=h*.30
    return f'<path d="M{w*.03} {y*.62}H{w*.39}M{w*.61} {y*.62}H{w*.97}" stroke="#8fb8ee" stroke-width="4"/><path d="M{w*.33} {y*.62}h{w*.05}M{w*.62} {y*.62}h{w*.05}" stroke="#ffae54" stroke-width="9" filter="url(#gl)"/>'+I(ic,w/2-y*.52,y*.02,y*1.04)+f'<g font-family="{fam}" font-weight="700" font-size="{size}" text-anchor="middle" letter-spacing="{sp}"><text x="{w/2+sp/2}" y="{h*.80}" fill="#3a8cff" opacity=".7" filter="url(#gl)">{t}</text><text x="{w/2+sp/2}" y="{h*.80+6}" fill="#0a1234" stroke="#0a1234" stroke-width="14" stroke-linejoin="round">{t}</text><text x="{w/2+sp/2}" y="{h*.80}" fill="url(#st)" stroke="#eaf5ff" stroke-width="1.5">{t}</text></g>'
def sheet_hall():
    s=plate(183,1078,534,102)+I(item('supply'),228,1090,84,78)+'<path d="M356 1100V1158" stroke="#59d0ff" stroke-width="3" filter="url(#gs)"/>'
    s+=plate(44,1201,392,95)+I(item('codex'),84,1212,76,74)+'<path d="M191 1222V1274" stroke="#59d0ff" stroke-width="3" filter="url(#gs)"/>'
    s+=plate(462,1201,392,95)+I(item('forge'),508,1212,76,74)+'<path d="M617 1222V1274" stroke="#59d0ff" stroke-width="3" filter="url(#gs)"/>'
    s+=go(30,1366,836,164)
    s+=plate(19,1556,860,144,cut=.16)+''.join(f'<path d="M{x} 1578V1676" stroke="#5f86c4" stroke-width="2" opacity=".6"/>' for x in(172,304,448,594,738))
    for k,x in zip(['home','heroes','forge','codex','coin'],[98,236,377,521,667]):s+=I(item(k),x-29,1575,58)
    s+=''.join(f'<circle cx="{x}" cy="1606" r="6.5" fill="#dcecff"/>' for x in(788,804,820))
    s+=plate(577,16,108,61,cut=.2)+I(item('supply'),588,26,40)+plate(709,16,177,61,cut=.2)+I(item('coin'),722,25,42)+'<path d="M853 32V60M839 46H867" stroke="#ffae54" stroke-width="6"/>'
    return s
def art(name):
    import base64
    f=sys.argv[3] if len(sys.argv)>3 else '';return ''
def jobs():
    yield 'controls',1254,1254,go(13,25,1229,290,item('forge'))+''.join(plate(27,y,1201,h,f,e,.2,g)+(I(FI[k],27+1201*.115,y+h*.17,h*.66)+f'<path d="M{27+1201*.302} {y+h*.24}V{y+h*.76}" stroke="#8ae6ff" stroke-width="5" opacity=".8"/>' if k else '') for k,y,h,f,e,g in[('assault',338,207,'nv','ed',None),('fortress',564,207,'nv','ed',None),('balanced',792,215,'or','eo','#ff7a22'),(None,1024,210,'rd','er','#ff4060')])
    yield 'regalia',1254,1254,hexa(295,34,662,542)+go(25,603,1202,329)+plate(31,976,1191,239,cut=.2)
    yield 'stones',1536,1024,''.join(hexa(48+i%3*480,49 if i<3 else 529,480,416,I(rune(k),48+i%3*480+112,(49 if i<3 else 529)+78,256,260)) for i,k in enumerate(['guard','archer','mage','rogue','cleric','storm']))
    yield 'specials',1254,1254,''.join(hexa(18+i%2*618,42 if i<2 else 658,600,525,I(special(k),18+i%2*618+145,(42 if i<2 else 658)+105,310,315)) for i,k in enumerate(['bomb','heal','skull','star']))
    yield 'emblems',1448,1086,''.join(I(item(k),i%4*362+28,i//4*362+28,306) for i,k in enumerate(['home','heroes','forge','codex','coin','supply','rune','trophy','wall','sword','map','settings']))
    yield 'marks',1254,1254,''.join(I(mark(i),i%2*627+52,i//2*627+52,523) for i in range(4))
    yield 'plate',2176,723,'<g>'+plate(150,262,1876,204,cut=.35)+'<path d="M40 364L150 300V428ZM2136 364L2026 300V428Z" fill="url(#st)"/><path d="M180 364H210M1966 364H1996" stroke="#ff6078" stroke-width="26" filter="url(#gl)"/></g>'
    B=[('#1c9cb4',RP['guard'][1],'#c8fbff'),('#33508f','M50 14L60 42H88L65 58L74 88L50 70L26 88L35 58L12 42H40Z','#e4eeff'),('#3c8ccc','M50 12V88M17 31L83 69M83 31L17 69M50 12L42 22M50 12L58 22M50 88L42 78M50 88L58 78','#f0fbff'),('#7440b8',RP['rogue'][1],'#f0d8ff'),('#d06020','M14 74L20 30L38 50L50 20L62 50L80 30L86 74Z M14 86H86','#fff0cc')]
    yield 'badges',2172,724,''.join(f'<g transform="translate({x} 77)"><path d="M208 6L400 70V270C400 400 320 490 208 542C96 490 16 400 16 270V70Z" fill="{c}" stroke="#070c20" stroke-width="22"/><path d="M208 6L400 70V270C400 400 320 490 208 542C96 490 16 400 16 270V70Z" fill="url(#hp)" stroke="url(#ed)" stroke-width="13"/><path d="M208 40L370 94V268C370 380 300 458 208 504C116 458 46 380 46 268V94Z" fill="#000a24" fill-opacity=".28" stroke="#fff" stroke-opacity=".35" stroke-width="4"/>{I(f"""<path d="{d}" fill="none" stroke="{q}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round" filter="url(#gs)"/>""",88,130,240)}</g>' for (c,d,q),x in zip(B,[19,449,878,1306,1734]))
    yield 'crest-ko',1100,400,crest(1100,400,'아스트라베인','Do Hyeon',196,sp=-2)
    yield 'crest-en',1100,400,crest(1100,400,'ASTRAVANE','Chakra Petch',176,sp=8)
    yield 'crest-ja',1100,400,crest(1100,400,'アストラヴェイン','Noto Sans CJK JP',134,sp=-4)
    yield 'crest-zh-Hans',1100,400,crest(1100,400,'星帆舰队','Noto Sans CJK SC',178,sp=22)
    yield 'hall-ui',898,1752,sheet_hall()
    # 제어기 단추 (휴대폰: y0=1470, 컴퓨터: x0=1050,y0=620)
    F=[('assault','nv','ed',None),('fortress','nv','ed',None),('balanced','or','eo','#ff7a22')]
    def btn(x,y,w,h,f):k,a,b,c=f;return plate(x+3,y+3,w-6,h-6,a,b,.2,c)+I(FI[k],x+w*.2,y+h*.2,h*.6)
    yield 'forge-ui',852,1846,''.join(btn(l,1470+t,w,h,f) for (l,t,w,h),f in zip([(26,13,264,96),(300,13,252,96),(562,12,264,97)],F))+go(28,1470+130,794,185,item('forge'))+solid(178,992,176,135,'guard')+solid(335,1032,201,140,'archer')+solid(518,991,173,135,'mage')
    yield 'forge-pc-ui',1672,941,''.join(btn(1050+l,620+t,w,h,f) for (l,t,w,h),f in zip([(17,9,186,70),(211,9,186,70),(405,8,198,73)],F))+go(1067,717,586,161,item('forge'))
    yield 'stone-ui',852,1846,solid(156,976,178,143,'rogue')+solid(340,976,174,143,'cleric')
    # 정비창 함포 6종 (옆모습 600x200) 과 유물 16종
    gun={'guard':f'<path d="M30 70H210V140H30Z" fill="url(#st)" {S}/><path d="M60 50H180V72H60Z" fill="#2f5cc0" {S}/><path d="M210 78H520V98H210ZM210 112H520V132H210Z" fill="url(#st)" {S}/><path d="M505 72H560V104H505ZM505 106H560V138H505Z" fill="#33477c" {S}/><path d="M90 140H150L170 180H70Z" fill="#33477c" {S}/>',
    'archer':f'<path d="M20 76H190V136H20Z" fill="url(#st)" {S}/><path d="M190 78H575V92H190ZM190 118H575V132H190Z" fill="url(#st)" {S}/>'+''.join(f'<path d="M{x} 66H{x+22}V144H{x}Z" fill="#2f8c5c" {S}/>' for x in(230,310,390,470))+f'<path d="M80 136H140L150 178H70Z" fill="#33477c" {S}/><path d="M60 54H150V76H60Z" fill="#2f8c5c" {S}/>',
    'mage':f'<path d="M24 78H220V134H24Z" fill="url(#st)" {S}/><circle cx="270" cy="106" r="62" fill="url(#orb)" stroke="#0c1430" stroke-width="4"/><ellipse cx="270" cy="106" rx="80" ry="24" fill="none" stroke="url(#st)" stroke-width="10"/><path d="M340 80L520 58V154L340 132Z" fill="url(#st)" {S}/><path d="M520 50H556V162H520Z" fill="#c8481c" {S}/><path d="M80 134H140V176H80Z" fill="#33477c" {S}/>',
    'rogue':''.join(f'<g transform="translate({d} {y})"><path d="M20 20H170V58H20Z" fill="#4c3c78" {S}/><path d="M170 24H480L560 39L480 54H170Z" fill="url(#st)" {S}/><path d="M200 39H500" stroke="#d890ff" stroke-width="6" filter="url(#gl)"/></g>' for d,y in((10,24),(30,96)))+f'<path d="M70 70H130V130H70Z" fill="#33477c" {S}/>',
    'cleric':f'<path d="M30 82H300V126H30Z" fill="url(#st)" {S}/><circle cx="320" cy="104" r="38" fill="#d8a53a" {S}/><path d="M340 84L470 44L540 62L470 74L372 110ZM340 124L470 164L540 146L470 134L372 98Z" fill="url(#st)" {S}/><circle cx="520" cy="104" r="14" fill="#ffe08a" filter="url(#gl)"/><path d="M70 60H150V82H70Z" fill="#d8a53a" {S}/><path d="M80 126H140V172H80Z" fill="#33477c" {S}/>',
    'storm':f'<path d="M24 74H200V138H24Z" fill="url(#st)" {S}/><path d="M200 92H500V120H200Z" fill="#33477c" {S}/>'+''.join(f'<ellipse cx="{x}" cy="106" rx="13" ry="{r}" fill="#1f9ac0" {S}/>' for x,r in((230,46),(280,42),(330,38),(380,34),(430,30)))+f'<circle cx="524" cy="106" r="28" fill="url(#st)" {S}/><path d="M548 80L572 96L562 104L590 130" fill="none" stroke="#8cf0ff" stroke-width="6" filter="url(#gl)"/><path d="M80 138H140V178H80Z" fill="#33477c" {S}/>'}
    g=lambda d,c='#59d0ff':f'<path d="{d}" fill="none" stroke="{c}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round" filter="url(#gs)"/>'
    pl=lambda a,b,ex='':f'<path d="M20 14H80L92 34L80 88H20L8 34Z" fill="{a}" {S}/><path d="M30 26H70L78 38L70 76H30L22 38Z" fill="{b}" stroke="url(#ed)" stroke-width="3"/>'+ex
    gun2=lambda k:f'<g transform="rotate(-28 50 50) translate(4 34) scale(.155)">{gun[k]}</g>'
    G2=[gun2(k) for k in('guard','archer','mage','rogue','cleric','storm')]+[pl('url(#st)','#2f5cc0',g('M34 50H66M50 34V66')),pl('url(#st)','#2f8c5c',g('M34 58L50 42L66 58','#8cffc0')),pl('#4c3c78','#231a4c',g('M34 62C42 30 58 70 66 38','#d890ff')),I(special('star'),0,0,100).replace('overflow="visible"','overflow="visible"')+'<circle cx="50" cy="50" r="40" fill="none" stroke="url(#ed)" stroke-width="6"/>',item('wall'),mark(2)]
    yield 'gear',1200,100,''.join(f'<g transform="translate({i*100} 0)">{x}</g>' for i,x in enumerate(G2))
    yield 'guns',600,1200,''.join(f'<g transform="translate(0 {i*200})">{gun[k]}</g>' for i,k in enumerate(['guard','archer','mage','rogue','cleric','storm']))
    o='#ffae54';rel=[special('skull'),special('star'),g('M50 20A30 30 0 1 0 50.1 20M50 6V30M50 70V94M6 50H30M70 50H94')+'<circle cx="50" cy="50" r="7" fill="#ffae54"/>',g('M50 8L84 22V50C84 72 68 84 50 92C32 84 16 72 16 50V22Z')+g('M50 34V66M34 50H66','#8cffc0'),f'<circle cx="50" cy="50" r="24" fill="url(#orb)" filter="url(#gl)"/>'+g('M50 8V18M50 82V92M8 50H18M82 50H92M20 20L28 28M72 72L80 80M80 20L72 28M28 72L20 80',o),g('M14 50C22 20 36 20 44 50S66 80 74 50S84 30 90 44')+g('M14 66C22 36 36 36 44 66',o),g('M34 44V30A16 16 0 0 1 66 30V44')+f'<rect x="22" y="44" width="56" height="44" rx="8" fill="url(#st)" {S}/><circle cx="40" cy="66" r="7" fill="#ffae54"/><circle cx="60" cy="66" r="7" fill="#59d0ff"/>',g('M18 78A40 40 0 1 1 82 78')+g('M50 56L68 32',o)+'<circle cx="50" cy="56" r="7" fill="#fff"/>',g('M12 12H34M12 12V34M88 12H66M88 12V34M12 88H34M12 88V66M88 88H66M88 88V66')+g('M50 34L66 50L50 66L34 50Z',o),f'<path d="M20 30H62L74 42V56H52L44 86H26L32 56H20Z" fill="url(#st)" {S}/>'+g('M80 48L92 42M82 58H95M78 36L84 24',o),g('M50 54V90M34 90H66')+g('M30 38A28 28 0 0 1 70 38M18 26A44 44 0 0 1 82 26',o)+'<circle cx="50" cy="48" r="8" fill="#fff"/>',f'<rect x="24" y="24" width="52" height="52" rx="8" fill="url(#eo)" {S}/>'+g('M36 24V10M50 24V10M64 24V10M36 90V76M50 90V76M64 90V76M24 36H10M24 50H10M24 64H10M90 36H76M90 50H76M90 64H76')+special('star').replace('<g ','<g transform="translate(30 29) scale(.4)" ',1).split('<circle')[0],item('codex'),g('M58 6L24 54H48L40 94L78 42H54Z',o),f'<path d="M14 20H44V34H30V52L54 66L40 84L18 64V34H14Z" fill="url(#eo)" {S}/>'+g('M60 74L74 62L90 74V90H60Z'),g('M50 16A34 34 0 1 0 50.1 16','#ff5c74')+g('M50 34A16 16 0 1 0 50.1 34M50 4V20M50 80V96M4 50H20M80 50H96','#ff9cac')]
    yield 'relics',1536,96,''.join(f'<rect x="{i*96+3}" y="3" width="90" height="90" rx="16" fill="#111c46" stroke="#4c74bc" stroke-width="3"/>'+I(r,i*96+15,15,66) for i,r in enumerate(rel))
    yield 'hammer',240,120,f'<g transform="rotate(20 120 60)">{I(mark(1),60,0,120)}</g>'
    # 옛 작은 그림 묶음 (FF_SKIN)
    sq=lambda w,h,ic:plate(1,1,w-2,h-2,cut=.14,pat=False)+ic
    for k in('assault','fortress','balanced'):w=138 if k=='balanced' else 136;yield 'k_'+k,w,134,sq(w,134,I(FI[k],28,26,80))
    yield 'k_spin',506,176,go(2,2,502,172)
    yield 'k_gem',200,116,sq(200,116,I(item('rune'),38,26,62))
    yield 'k_auto',138,134,sq(138,134,I(item('heroes'),34,18,70)+f'<path d="M40 104H98" stroke="#ffae54" stroke-width="6" filter="url(#gs)"/>')
    yield 'k_x2',138,134,sq(138,134,'<path d="M36 30L62 52L36 74M70 30L96 52L70 74" fill="none" stroke="url(#st)" stroke-width="11"/><text x="69" y="116" text-anchor="middle" font-family="Chakra Petch" font-weight="700" font-size="36" fill="#dcecff">x2</text>')
    yield 'k_plate',348,130,sq(348,130,'')
    yield 'k_tabA',264,230,plate(1,1,262,228,'or','eo',.12)
    yield 'k_tabI',244,230,plate(1,1,242,228,'nv','ed',.12)
    yield 'k_trim',334,46,'<rect width="334" height="46" fill="#111a3a"/><path d="M0 3H334M0 43H334" stroke="#5f86c4" stroke-width="3"/><path d="M30 23H130M204 23H304" stroke="#59d0ff" stroke-width="4" stroke-dasharray="14 8"/><path d="M167 6L186 23L167 40L148 23Z" fill="#ff8a34" stroke="#ffe0b0" stroke-width="2"/>'
    for n,a,b in(('frame','#8fa6cc','#33477c'),('drumGold','#ffd480','#a8641c'),('drumIron','#68708c','#1c2138'),('drumFrost','#c4f0ff','#3c84c4')):
        yield 'k_'+n,1200,540,f'<defs><linearGradient id="fr" x2="0" y2="1"><stop stop-color="{a}"/><stop offset=".5" stop-color="{b}"/><stop offset="1" stop-color="{a}"/></linearGradient><linearGradient id="dr" x2="0" y2="1"><stop stop-color="#0a1230"/><stop offset=".5" stop-color="#2c4480"/><stop offset="1" stop-color="#0a1230"/></linearGradient></defs><rect width="1200" height="540" fill="#0b1126"/><path d="M90 130L160 60H980L1050 130V410L980 480H160L90 410Z" fill="url(#fr)" stroke="#05081a" stroke-width="8"/><path d="M90 130L160 60H980L1050 130V410L980 480H160L90 410Z" fill="url(#hp)"/>'+''.join(f'<rect x="{x}" y="125" width="200" height="290" rx="18" fill="url(#dr)" stroke="#05081a" stroke-width="10"/><rect x="{x+6}" y="131" width="188" height="278" rx="14" fill="none" stroke="{a}" stroke-width="3"/>' for x in(232,460,688))+f'<path d="M150 200V340M992 200V340" stroke="#59d0ff" stroke-width="12" stroke-dasharray="26 12" filter="url(#gl)"/><path d="M500 46H640L618 78H522Z" fill="url(#fr)" stroke="#05081a" stroke-width="5"/><circle cx="1120" cy="110" r="38" fill="url(#orb)" stroke="#05081a" stroke-width="5"/><path d="M1120 150V300H1050" fill="none" stroke="url(#fr)" stroke-width="26"/>'
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(device_scale_factor=1);N=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'node_modules/@fontsource')
    import base64;ff=lambda f:base64.b64encode(open(N+'/'+f,'rb').read()).decode()
    css=f"@font-face{{font-family:'Do Hyeon';src:url(data:font/woff2;base64,{ff('do-hyeon/files/do-hyeon-korean-400-normal.woff2')})}}@font-face{{font-family:'Chakra Petch';font-weight:700;src:url(data:font/woff2;base64,{ff('chakra-petch/files/chakra-petch-latin-700-normal.woff2')})}}*{{margin:0}}body{{background:transparent}}"
    for n,w,h,s in jobs():
        if PICK and PICK not in n:continue
        g.set_viewport_size({'width':w,'height':h});g.set_content(f'<style>{css}</style><svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="display:block">{DEF}{s}</svg>');g.evaluate('document.fonts.ready');g.wait_for_timeout(60);g.screenshot(path=f'{O}/{n}.png',omit_background=True);print(n,end=' ',flush=True)
    b.close()
