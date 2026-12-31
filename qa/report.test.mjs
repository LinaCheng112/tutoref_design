import test from 'node:test'
import assert from 'node:assert/strict'
import {allowed} from './report.mjs'
const summerId = 'summer-test'

const winter = {id:'a',academic_year:'28',semester_period:'冬',label:'28 冬',is_active:true,is_readonly:false}
test('28 冬與 28 夏',()=>{
  assert.ok(allowed(winter))
  assert.ok(allowed({...winter,semester_period:'夏',label:'28 夏'}))
})
test('27 夏須同時符合固定 ID 和期間',()=>{
  const summer = {...winter,id:summerId,label:'27 夏',academic_year:'27',semester_period:'夏'}
  assert.ok(allowed(summer,summerId))
  assert.ok(!allowed(summer,''))
  assert.ok(!allowed(summer,'wrong'))
  for (const patch of [{id:'other'},{is_readonly:true},{is_active:false},{academic_year:'28'}])
    assert.ok(!allowed({...summer,...patch},summerId))
})
test('拒絕錯期、標籤矛盾、封存及資料不足',()=>{
  assert.ok(!allowed(null))
  for(const patch of [{id:null},{academic_year:27,label:'27 冬'},{label:'28 夏'},
    {semester_period:'秋',label:'28 秋'},{is_active:false},{is_readonly:true},{is_readonly:undefined}])
    assert.ok(!allowed({...winter,...patch}))
})
