# /// script
# dependencies = [
#   "pulp[cbc]",
# ]
# ///
import re
import sys
from collections import defaultdict

import pulp

txt = sys.stdin.read()

pos = {}
know = defaultdict(list)

prob = pulp.LpProblem()

variables = {}
def add_var(name):
    if name + "_x" not in variables:
        variables[name + "_x"] = prob.add_variable(name + "_x")
    if name + "_y" not in variables:
        variables[name + "_y"] = prob.add_variable(name + "_y")

for line in txt.split("\n"):
    if m := re.fullmatch(r"([A-Z]+) is at (\d+),(\d+)", line):
        add_var(m.group(1))
        prob += variables[m.group(1) + "_x"] == int(m.group(2))
        prob += variables[m.group(1) + "_y"] == int(m.group(3))
    elif m := re.fullmatch(r"([A-Z]+) is ([+\-]\d+),([+\-]\d+) from ([A-Z]+)", line):
        add_var(m.group(1))
        add_var(m.group(4))
        prob += variables[m.group(1) + "_x"] == variables[m.group(4) + "_x"] + int(m.group(2))
        prob += variables[m.group(1) + "_y"] == variables[m.group(4) + "_y"] + int(m.group(3))
    elif m := re.fullmatch(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", line):
        add_var(m.group(1))
        add_var(m.group(2))
        add_var(m.group(3))
        prob += 2 * variables[m.group(1) + "_x"] == variables[m.group(2) + "_x"] + variables[m.group(3) + "_x"]
        prob += 2 * variables[m.group(1) + "_y"] == variables[m.group(2) + "_y"] + variables[m.group(3) + "_y"]

x = prob.solve(pulp.COIN_CMD(msg=0))
var = "X"
print(int(variables[f"{var}_x"].value()), int(variables[f"{var}_y"].value()), sep=",")

