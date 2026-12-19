/* Member-only scope: 團本 is not a lesson family. */
function memberRoles(family) { return ROLES.filter(r => family === '團本' ? r === '教案組長' : r !== '教案組長'); }
function memberIdentityValid(row) {
  return MEMBER_FAMILIES.includes(row.family) && row.roles.length > 0 && row.roles.every(r => memberRoles(row.family).includes(r));
}
function memberFamilyLabel(family) { return family === '團本' ? family : family + '家'; }
function toggleSingleFamily(family) {
  const s = ui.add.single;
  if (!MEMBER_FAMILIES.includes(family) || (family === '團本') !== s.roles.includes('教案組長')) return;
  toggleArr(s.families, family);
}
function toggleSingleRole(role) {
  const s = ui.add.single;
  if (role === '教案組長') {
    const on = s.roles.includes(role);
    s.roles = on ? [] : [role]; s.families = on ? [] : ['團本'];
  } else {
    s.roles = s.roles.filter(r => r !== '教案組長');
    s.families = s.families.filter(f => f !== '團本');
    const i = s.roles.indexOf(role); i < 0 ? s.roles.push(role) : s.roles.splice(i,1);
  }
  renderMain();
}
function changeMemberFamily(index, family) {
  const row = me3.rows[index];
  if (!MEMBER_FAMILIES.includes(family)) return;
  row.family = family;
  row.roles = family === '團本' ? ['教案組長'] : row.roles.filter(r => r !== '教案組長');
  renderMemberEdit();
}
