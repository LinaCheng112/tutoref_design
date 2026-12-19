"""Scoped member behavior and reviewed copy reductions; never edits master."""
import json

def refine_master(html, base):
    def replace(old, new):
        nonlocal html
        assert old in html, f'Missing member patch: {old[:90]}'
        html = html.replace(old, new)
    replace("const ROLES = ['撰寫者', '家長', '驗收者', '教案組長'];", "const ROLES = ['撰寫者', '家長', '驗收者', '教案組長'];\nconst MEMBER_FAMILIES = [...FAMILIES, '團本'];")
    replace("[['初來', ['教案組長']]]", "[['團本', ['教案組長']]]")
    replace('families: uniq(ids.map(i => i.family))', 'families: uniq(ids.map(i => i.family)).filter(f => FAMILIES.includes(f))')
    replace("m.families.map(f => f + '家').join('、') || '尚無身份'", "m.families.map(f => f + '家').join('、') || (m.roles.has('教案組長') ? '團本' : '尚無身份')")
    start = html.index('/* ===================== 成員管理 (S2)')
    end = html.index('/* ===================== 設定與期別管理 (S1)', start)
    prefix, section, suffix = html[:start], html[start:end], html[end:]
    section = section.replace('...FAMILIES', '...MEMBER_FAMILIES').replace('FAMILIES.filter(', 'MEMBER_FAMILIES.filter(').replace('FAMILIES.find(', 'MEMBER_FAMILIES.find(').replace('FAMILIES.length', 'MEMBER_FAMILIES.length')
    section = section.replace('${i.family}家', '${memberFamilyLabel(i.family)}').replace('`${ui.memberTab}家：`', '`${memberFamilyLabel(ui.memberTab)}：`').replace('${f}家・', '${memberFamilyLabel(f)}・')
    section = section.replace("me3.rows[${i}].family=this.value;renderMemberEdit()", "changeMemberFamily(${i},this.value)")
    section = section.replace('${ROLES.map(x =>', '${memberRoles(r.family).map(x =>')
    section = section.replace('${FAMILIES.map(f =>', '${MEMBER_FAMILIES.map(f =>')
    section = section.replace('onclick="toggleArr(ui.add.single.families,', 'onclick="toggleSingleFamily(').replace('onclick="toggleArr(ui.add.single.roles,', 'onclick="toggleSingleRole(')
    # Choose the role before the family options that depend on it.
    family_start = section.index('<div class="span2"><span class="flabel">家別（可複選）')
    role_start = section.index('<div class="span2"><span class="flabel">角色（可複選，套用到所選家別）', family_start)
    role_end = section.index('</div></div></div><p class="field-error">', role_start) + len('</div></div>')
    section = section[:family_start] + section[role_start:role_end] + section[family_start:role_start] + section[role_end:]
    # Single-form family options mirror role compatibility; no explanatory paragraph needed.
    section = section.replace('aria-pressed="${s.families.includes(f)}"', 'aria-pressed="${s.families.includes(f)}" ${(f === \'團本\') !== s.roles.includes(\'教案組長\') ? \'disabled\' : \'\'}')
    section = section.replace("if (!row.roles.length) return", "if (!memberIdentityValid(row)) return")
    section = section.replace("  const s = ui.add.single;\n  ui.add.err", "  const s = ui.add.single;\n  if (s.families.length && s.roles.length && s.families.some(f => !memberIdentityValid({family:f, roles:s.roles}))) return;\n  ui.add.err")
    section = section.replace("function openSendAuth() {\n", "function openSendAuth() {\n  if (ui.add.preview.some(r => !memberIdentityValid(r))) return;\n")
    section = section.replace("  const changes = memberChanges(m);\n  const oldName", "  if (!me3.cleared && kept.some(r => !memberIdentityValid(r))) return;\n  const changes = memberChanges(m);\n  const oldName")
    html = prefix + section + suffix
    for item in sorted(json.loads((base / 'copy-edits.json').read_text()), key=lambda x: len(x['before']), reverse=True):
        assert item['before'] in html, f'Missing copy target: {item["before"][:70]}'
        html = html.replace(item['before'], item['after'])
    return html
