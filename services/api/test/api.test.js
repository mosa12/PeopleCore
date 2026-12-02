import test from "node:test";import assert from "node:assert/strict";
const base="http://localhost:4000/api/v1";const headers={"content-type":"application/json","authorization":"Bearer demo-token:Administrator"};
test("health endpoint returns healthy",async()=>{const r=await fetch(base+"/health");assert.equal(r.status,200);assert.equal((await r.json()).data.status,"healthy")});
test("employee creation validates email",async()=>{const r=await fetch(base+"/employees",{method:"POST",headers,body:JSON.stringify({name:"Test Person",email:"bad",department:"QA",role:"Tester",salary:100})});assert.equal(r.status,400)});
test("employee creation success",async()=>{const r=await fetch(base+"/employees",{method:"POST",headers,body:JSON.stringify({name:"Test Person",email:"test.person@demo.local",department:"QA",role:"Tester",salary:100})});assert.equal(r.status,201)});
test("employee endpoint responds with pagination",async()=>{const r=await fetch(base+"/employees",{headers});const j=await r.json();assert.equal(r.status,200);assert.ok(Array.isArray(j.data.items))});
