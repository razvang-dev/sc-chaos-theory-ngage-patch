#!/usr/bin/env python3
"""Patches retail 1.0.240 (6r73.app) of Splinter Cell Chaos Theory for N-Gage:
- the C+number debug keys of the 1.0.72 press build
- retail's own hidden "no mission fail" cheat, on C+8
- Extras menu (9 outfits, Full equipment) and all missions unlocked,
  and the choices made there kept
by RazvanG, https://github.com/razvang-dev
usage: patch_6r73_debug_keys.py IN.app OUT.app"""
import sys,struct,hashlib
from keystone import Ks,KS_ARCH_ARM,KS_MODE_ARM
BASE=0x10000000
STR=dict(ver='1.0.240',fd='FPSDraw: %d',fu='FPSUpdate: %d',cam='cam : %d, %d, %d',pos='pos : %d, %d, %d',rot='rot : %d, %d, %d',
 pc='Perf chars: %d',pr='     rooms: %d',pq='     quads: %d',po='     obj  : %d',skip='SkipUpdate',inv='Invincibility On',vis='Invisibility On',eq='Full Equipment',door='Open all doors',fail='No mission fail',hud='hud')
# extra fields appended to the 0x5c-byte game object
MODE,SKIP,Y,UPD,DRW,FLAG,SIZE=0x5c,0x60,0x64,0x68,0x74,0x80,0x84
def src(rel):
    n=[0]
    def S(reg,k):            # position independent address of a string: no relocation entries needed
        n[0]+=1; return f"""
sref{n[0]}_{k}: add {reg}, pc, #{rel.get((n[0],k),0)&0xff}
 add {reg}, {reg}, #{rel.get((n[0],k),0)&0xff00}"""
    def stat(k,off): return f"""
 ldr r2, [r4, #0x2c]
 add r2, r2, #0x2700
 ldr r2, [r2, #{off-0x2700}]
{S('r1',k)}
 bl fmtline"""
    def xyz(k,reg,o): return f"""
 ldr r3, [{reg}, #{o+8}]
 str r3, [sp]
 ldr r2, [{reg}, #{o}]
 ldr r3, [{reg}, #{o+4}]
{S('r1',k)}
 bl fmtline"""
    def chk(i,k): return f"""
 mov r1, #{i}
 bl cheat_on
 cmp r0, #0
 beq no{i}
 mov r0, r4
{S('r1',k)}
 bl line
no{i}:"""
    def key(idx,lab): return f"""
 add r0, r5, #4
 mov r1, #{idx}
 bl #0x100873f0
 tst r0, #0xff
 beq k{idx}
 {lab}
k{idx}:"""
    return f"""
ctor:
 push {{r4, lr}}
 bl #0x100ec68c
 mov r4, #1
 str r4, [r0, #{MODE}]
 mov r4, #0
 str r4, [r0, #{SKIP}]
 str r4, [r0, #{Y}]
 str r4, [r0, #{FLAG}]
 str r4, [r0, #{UPD+4}]
 str r4, [r0, #{UPD+8}]
 str r4, [r0, #{DRW+4}]
 str r4, [r0, #{DRW+8}]
 ldr r1, [r0, #0x38]
 ldr r1, [r1, #0x24]
 str r1, [r0, #{UPD}]
 str r1, [r0, #{DRW}]
 pop {{r4, lr}}
 bx lr
profile_loaded:
 push {{r4, r5, lr}}
 bl #0x100c7b84
 ldr r5, [r4, #0x18]
 bl unlock
 tst r5, #0x400000
 ldrne r3, [r4, #0x18]
 bicne r3, r3, #0x300000
 andne r5, r5, #0x300000
 orrne r3, r3, r5
 strne r3, [r4, #0x18]
 ldr r3, [r4, #0x2c]
 sub r3, r3, #0xa
 cmp r3, #8
 movhi r3, #0xa
 strhi r3, [r4, #0x2c]
 mov r0, r4
 bl ticks_restore
 pop {{r4, r5, lr}}
 bx lr
ticks_restore:
 ldr r3, [r0, #0x18]
 mvn r3, r3
 lsr r3, r3, #20
 and r3, r3, #3
 str r3, [r0, #0x28]
 bx lr
manager:
 push {{r4, lr}}
 bl #0x100e61c0
 mov r1, #6
 bl #0x101170a0
 pop {{r4, lr}}
 bx lr
extras_opened:
 push {{r4, lr}}
 bl manager
 cmp r0, #0
 blne ticks_restore
 pop {{r4, lr}}
 mov r6, r4
 bx lr
extras_changed:
 push {{r4, lr}}
 bl manager
 cmp r0, #0
 beq extras_same
 ldr r1, [r0, #0x18]
 ldr r2, [r0, #0x28]
 mvn r2, r2
 and r2, r2, #3
 bic r3, r1, #0x300000
 orr r3, r3, r2, lsl #20
 cmp r3, r1
 beq extras_same
 str r3, [r0, #0x18]
 bl #0x100c792c
extras_same:
 pop {{r4, lr}}
 mov r0, r7
 bx lr
outfit_chosen:
 push {{r4, lr}}
 str r6, [r0, #0x2c]
 bl #0x100c792c
 pop {{r4, lr}}
 bx lr
mission_start:
 ldr r3, [r5, #0x48]
 cmp r3, #0
 beq #0x100d393c
 ldr r3, [r3, #4]
 cmp r3, #0
 bne #0x100d393c
 bl manager
 cmp r0, #0
 blne ticks_restore
 b #0x100d393c
unlock:
 mvn r3, #0
 str r3, [r4, #0x18]
 mov r3, #0xff
 str r3, [r4, #0x24]
 bx lr
profile_reset:
 push {{r4, lr}}
 mov r4, r0
 bl #0x10068824
 mov r0, r4
 mov r1, #0xff
 bl #0x10069c68
 pop {{r4, lr}}
 bx lr
hook_keys:
 mov r0, r5
 bl keys
 tst r0, #0xff
 bne #0x100ecfbc
 ldr r3, [r5, #{SKIP}]
 cmp r3, #0
 mvnne r3, #0
 strne r3, [sp]
 b #0x100ecf44
hook_update:
 add r0, r5, #{UPD}
 bl count
 add r7, r7, #1
 b #0x100ecf44
hook_draw:
 mov r2, #1
 str r2, [r5, #{FLAG}]
 mov lr, pc
 bx ip
 mov r2, #0
 str r2, [r5, #{FLAG}]
 add r0, r5, #{DRW}
 bl count
 b #0x100ecfbc
hook_present:
 push {{r0, r1, r4, lr}}
 mov r4, r0
 bl #0x100e61c0
 mov r1, #0
 bl #0x101170a0
 cmp r0, #0
 ldrne r0, [r0, #0x230]
 cmpne r0, #0
 beq present_x
 ldr r1, [r0, #{FLAG}]
 cmp r1, #0
 ldrne r1, [r0, #0x30]
 cmpne r1, #0
 beq present_x
 cmp r1, r4
 bleq overlay
present_x:
 pop {{r0, r1, r4, lr}}
 mov ip, r0
 b #0x100952ec
count:
 ldr r1, [r5, #0x38]
 ldr r1, [r1, #0x24]
 ldr r2, [r0]
 sub r2, r1, r2
 ldr r3, [r0, #4]
 add r3, r3, #1
 cmp r2, #0x3e800
 strgt r3, [r0, #8]
 strgt r1, [r0]
 movgt r3, #0
 str r3, [r0, #4]
 bx lr
cheats:
 push {{r4, lr}}
 bl #0x100e61c0
 mov r1, #0xd
 bl #0x101170a0
 cmp r0, #0
 bne cheats_ok
 mov r0, #0x10
 bl #0x100abd00
 cmp r0, #0
 blne #0x10045cd8
cheats_ok:
 pop {{r4, lr}}
 bx lr
cheat_on:
 push {{r4, lr}}
 mov r4, r1
 bl cheats
 cmp r0, #0
 beq cheat_on_x
 mov r1, r4
 bl #0x10045d80
 and r0, r0, #0xff
cheat_on_x:
 pop {{r4, lr}}
 bx lr
toggle:
 push {{r4, lr}}
 mov r4, r1
 bl cheats
 cmp r0, #0
 movne r1, r4
 blne #0x10045d54
 pop {{r4, lr}}
 bx lr
keys:
 push {{r4, r5, lr}}
 mov r4, r0
 ldr r5, [r4, #0x38]
 add r0, r5, #4
 mov r1, #0x17
 bl #0x100873cc
 tst r0, #0xff
 beq keys_none
 {key(2,f'''ldr r2, [r4, #{MODE}]
 add r2, r2, #1
 cmp r2, #3
 moveq r2, #0
 str r2, [r4, #{MODE}]''')}
 {key(3,f'''ldr r2, [r4, #{SKIP}]
 eor r2, r2, #1
 str r2, [r4, #{SKIP}]''')}
 {key(5,'mov r1, #1'+chr(10)+' bl toggle')}
 {key(6,'mov r1, #0'+chr(10)+' bl toggle')}
 {key(7,'mov r1, #2'+chr(10)+' bl toggle')}
 {key(8,'mov r1, #3'+chr(10)+' bl toggle')}
 {key(9,'mov r1, #4'+chr(10)+' bl toggle')}
 mov r0, #1
 b keys_x
keys_none:
 mov r0, #0
keys_x:
 pop {{r4, r5, lr}}
 bx lr
overlay:
 push {{r4, r5, r6, r7, lr}}
 sub sp, sp, #0x44
 mov r4, r0
 ldr r3, [r4, #{MODE}]
 cmp r3, #0
 beq ov_x
 mov r2, #1
 str r2, [r4, #{Y}]
 cmp r3, #2
 bne ov_flags
 mov r0, r4
{S('r1','ver')}
 bl line
 ldr r2, [r4, #{DRW+8}]
{S('r1','fd')}
 bl fmtline
 ldr r2, [r4, #{UPD+8}]
{S('r1','fu')}
 bl fmtline
 bl #0x100e61c0
 mov r1, #1
 bl #0x101170a0
 cmp r0, #0
 beq ov_flags
 ldr r5, [r0, #0x18]
 cmp r5, #0
 beq ov_flags
 ldr r3, [r4]
ov_chain:
 cmp r3, #0
 beq ov_flags
 cmp r3, r5
 ldrne r3, [r3]
 bne ov_chain
 ldr r3, [r5, #0x48]
 bl actor
 beq ov_player
 add r6, r3, #0x20
 {xyz('cam','r6',0x64)}
ov_player:
 ldr r3, [r5, #0x24]
 cmp r3, #0
 beq ov_perf
 ldr r3, [r3, #0x10]
 bl actor
 beq ov_perf
 ldr r3, [r3, #0xa4]
 cmp r3, #0
 beq ov_perf
 ldr r6, [r3, #0x4c]
 cmp r6, #0
 beq ov_perf
 {xyz('pos','r6',0)}
 {xyz('rot','r6',0xc)}
ov_perf:
 {stat('pc',0x273c)}
 {stat('pr',0x2740)}
 {stat('pq',0x2744)}
 {stat('po',0x274c)}
ov_flags:
 ldr r3, [r4, #{SKIP}]
 cmp r3, #0
 beq ov_noskip
 mov r0, r4
{S('r1','skip')}
 bl line
ov_noskip:
 {chk(0,'inv')}
 {chk(1,'vis')}
 {chk(2,'eq')}
 {chk(3,'door')}
 {chk(4,'fail')}
ov_x:
 add sp, sp, #0x44
 pop {{r4, r5, r6, r7, lr}}
 bx lr
actor:
 cmp r3, #3
 movhi r3, #0
 addls r3, r5, r3, lsl #2
 ldrls r3, [r3, #0x38]
 cmp r3, #0
 ldrne r3, [r3, #0x5c]
 cmpne r3, #0
 bx lr
fmtline:
 mov ip, lr
 ldr r0, [sp]
 sub sp, sp, #0x5c
 str ip, [sp, #0x58]
 str r0, [sp]
 add r0, sp, #8
 bl #0x1010cdd0
 mov r0, r4
 add r1, sp, #8
 bl line
 ldr lr, [sp, #0x58]
 add sp, sp, #0x5c
 bx lr
line:
 push {{r4, r5, r6, r7, r8, lr}}
 sub sp, sp, #0x20
 mov r7, r0
 mov r8, r1
 add r4, sp, #0x10
 mov r0, r4
{S('r1','hud')}
 add r2, sp, #0xc
 bl #0x10130b24
 ldr r0, [r7, #0x30]
 mov r1, r4
 bl #0x10095148
 mov r6, r0
 ldr r0, [sp, #0x10]
 cmp r0, #0
 blne #0x100abd68
 mov r5, #0
 str r5, [r6, #0x140]
 mov r0, r6
 mov r1, #0x10000
 sub r1, r1, #1
 bl #0x100643b0
 mov r0, r4
 mov r1, r8
 add r2, sp, #0xc
 bl #0x10130b24
 mov r0, r6
 mov r1, r4
 bl #0x10064788
 add r3, r0, #0xa
 mov r2, #0xa
 str r2, [sp]
 str r5, [sp, #4]
 mov r2, #0x1000
 str r2, [sp, #8]
 ldr r0, [r7, #0x30]
 mov r1, #1
 ldr r2, [r7, #{Y}]
 bl #0x10095d10
 mov r0, r6
 mov r1, #1
 ldr r2, [r7, #{Y}]
 mov r3, r4
 bl #0x100643f8
 ldr r0, [sp, #0x10]
 cmp r0, #0
 blne #0x100abd68
 ldr r3, [r7, #{Y}]
 add r3, r3, #0xa
 str r3, [r7, #{Y}]
 add sp, sp, #0x20
 pop {{r4, r5, r6, r7, r8, lr}}
 bx lr
"""
def assemble(org):
    """Small two pass front end: keystone encodes single instructions, labels are ours."""
    ks=Ks(KS_ARCH_ARM,KS_MODE_ARM); rel={}
    import re
    for _ in range(3):
        lab={};code=[];a=org
        for l in src(rel).splitlines():
            l=l.strip()
            m=re.match(r'(\w+):\s*(.*)',l)
            if m: lab[m[1]]=a; l=m[2]
            if l: code.append((a,l)); a+=4
        end=a; pos={}; blob=b''
        for k,v in STR.items(): pos[k]=end+len(blob); blob+=v.encode()+b'\0'; blob+=b'\0'*(-len(blob)%4)
        for n,ad in lab.items():
            m=re.match(r'sref(\d+)_(\w+)',n)
            if m: rel[int(m[1]),m[2]]=pos[m[2]]-(ad+8)
    out=b''
    for a,l in code:
        m=re.match(r'(b|bl)(eq|ne|gt|lt)? (\w+)$',l)
        if m and m[3] in lab: l=f'{m[1]}{m[2] or ""} #{lab[m[3]]:#x}'
        e=bytes(ks.asm(l,a)[0]); assert len(e)==4,(l,e.hex()); out+=e
    assert all(0<=v<0x10000 for v in rel.values())
    return out+blob,lab
def patch(d):
    h=list(struct.unpack('<31I',d[:0x7c])); assert hashlib.sha256(d).hexdigest()==WANT,'not the 1.0.240 retail 6r73.app'
    size,off=h[12],h[25]; new,lab=assemble(BASE+size)
    c=bytearray(d[off:off+size]+new)
    def put(a,old,l):
        o=a-BASE; assert struct.unpack('<I',c[o:o+4])[0]==old,hex(a)
        c[o:o+4]=bytes(Ks(KS_ARCH_ARM,KS_MODE_ARM).asm(l,a)[0])
    put(0x100f491c,0xe3a0005c,f'mov r0, #{SIZE:#x}')
    put(0x100f492c,0x1bffdf56,f"blne #{lab['ctor']:#x}")
    put(0x100ecdd0,0xea00005b,f"b #{lab['hook_keys']:#x}")
    put(0x100ecf40,0xe2877001,f"b #{lab['hook_update']:#x}")
    put(0x100ecfb4,0xe1a0e00f,f"b #{lab['hook_draw']:#x}")
    put(0x100952e8,0xe1a0c000,f"b #{lab['hook_present']:#x}")
    put(0x100c75d4,0xeb00016a,f"bl #{lab['profile_loaded']:#x}")
    put(0x100c7640,0xe5845018,f"bl #{lab['unlock']:#x}")
    put(0x100c7644,0xe5845024,"mov r0, r0")
    put(0x100c78ec,0xebfe83cc,f"bl #{lab['profile_reset']:#x}")
    put(0x10060728,0xe1a06004,f"bl #{lab['extras_opened']:#x}")
    put(0x10060b70,0xe1a00007,f"bl #{lab['extras_changed']:#x}")
    put(0x100610f0,0xe580602c,f"bl #{lab['outfit_chosen']:#x}")
    put(0x100d390c,0x0a00000a,f"beq #{lab['mission_start']:#x}")
    n=len(new); h[12]+=n
    h[6]=sum(struct.unpack('<%dI'%(len(c)//4),c))&0xffffffff
    for i in (26,27,28,29):          # data, imports, relocations now start later
        if h[i]: h[i]+=n
    return struct.pack('<31I',*h)+bytes(c)+d[off+size:],lab
WANT='d7fbac998c14ec06b75780c447b0b8a1f90e08def61198b209b05eb227b279d5'
if __name__=='__main__':
    o,lab=patch(open(sys.argv[1],'rb').read()); open(sys.argv[2],'wb').write(o)
    print('ok',len(o),hashlib.sha256(o).hexdigest())
