#!/usr/bin/env python3
"""Run actual JavaScript model from laboratorio.html using Node.js."""
import pathlib
import re
import subprocess
import unittest

HTML = pathlib.Path(__file__).with_name("laboratorio.html").read_text(encoding="utf-8")

class LabTests(unittest.TestCase):
    def test_model_and_syntax(self):
        script = re.search(r"<script>(.*?)</script>", HTML, re.S).group(1)
        subprocess.run(["node", "--check"], input=script, text=True, check=True)
        model = re.search(r"const model=.*?;\n", script).group(0)
        checks = """
const assert = require('node:assert/strict');
const near = (x,y) => assert.ok(Math.abs(x-y)<1e-9, x+' != '+y);
near(model.ohm(3,1000,true).i,.003);
near(model.ohm(3,1000,true).p,.009);
near(model.ohm(5,220,false).i,0);
near(model.ohm(5,220,false).p,0);
near(model.ohm(0,220,true).i,0);
near(model.divider(5,1000,1000),2.5);
near(model.divider(5,2000,1000),5/3);
near(model.tau(10,100),1);
near(model.tau(4.7,100),.47);
near(model.rc(0,1,true),0);
near(model.rc(0,1,false),5);
near(model.rc(1,1,true),3.1606027941427883);
near(model.rc(1,1,false),1.8393972058572117);
near(model.rc(5,1,true),4.966310265004573);
near(model.wave(Math.PI/2,'sine'),1);
near(model.wave(3*Math.PI/2,'triangle'),-1);
near(model.wave(3*Math.PI/2,'square'),-1);
"""
        subprocess.run(["node"], input=model+checks, text=True, check=True)

if __name__ == "__main__":
    unittest.main()
