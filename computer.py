from dataclasses import dataclass
from typing import Callable

@dataclass(slots=True)
class Instruction:
    name: str
    func: Callable[[int, list[int]], int]

toInt8Byte = lambda x: int(x if x >= 0 else -(x)) % 256

def inst_load(p: int, m: list[int]) -> int:
    m[m[p+1]] = m[p+2]
    return 3

def inst_add(p: int, m: list[int]) -> int:
    m[m[p+1]] = toInt8Byte(m[m[p+2]] + m[m[p+3]])
    return 4

def inst_sub(p: int, m: list[int]) -> int:
    m[m[p+1]] = toInt8Byte(m[m[p+2]] - m[m[p+3]])
    return 4

def inst_mult(p: int, m: list[int]) -> int:
    m[m[p+1]] = toInt8Byte(m[m[p+2]] * m[m[p+3]])
    return 4

def inst_div(p: int, m: list[int]) -> int:
    m[m[p+1]] = toInt8Byte(m[m[p+2]] / m[m[p+3]])
    return 4

def inst_sqrt(p: int, m: list[int]) -> int:
    m[m[p+1]] = toInt8Byte(m[m[p+2]] ** 0.5)
    return 3

def inst_read(p: int, m: list[int]) -> int:
    m[m[p+1]] = toInt8Byte(int(input("[READ] > ")))
    return 2

def inst_write(p: int, m: list[int]) -> int:
    print(f"[PROG] {m[m[p+1]]}")
    return 2

def inst_stop(p: int, m: list[int]) -> int:
    return -1

ist = {
    1: Instruction("load", inst_load),
    2: Instruction("add", inst_add),
    3: Instruction("sub", inst_sub),
    4: Instruction("mult", inst_mult),
    5: Instruction("div", inst_div),
    6: Instruction("sqrt", inst_sqrt),
    7: Instruction("read", inst_read),
    8: Instruction("write", inst_write),
    9: Instruction("stop", inst_stop),
}

def run_prog(m: list[int]):
    count = 0
    p = 0
    while True:
        try:
            inst = ist[m[p]]
        except ValueError:
            print(f"[ERROR] Instruction {m[p]} not found")
            return
        print(f"[INST] location={p} id={m[p]} name={inst.name}")
        returncode = inst.func(p, m)
        count += 1
        if returncode == -1:
            break
        p += returncode
    print(f"[RESU] {count} CPU cycles runned!")


def compile(src: str, out: str):
    srcfile = open(src, "r")
    outfile = open(out, "wb")
    variables = {}
    for line in srcfile.readlines():
        inst = line.strip().split("#")[0].split()
        if not inst:
            continue
        elif inst[0].isnumeric():
            inst_code = int(inst[0])
        elif inst[0] == "define":
            variables[inst[1]] = int(inst[2])
            continue
        else:
            inst_code = [k for k, v in ist.items() if v.name == inst[0]][0]
        outfile.write(bytes([inst_code]))
        for i in inst[1:]:
            if i.isnumeric():
                outfile.write(bytes([int(i)]))
            elif i in variables:
                outfile.write(bytes([variables[i]]))
            else:
                print(f"Error! Symbol '{i}' not found!")
                return
    outfile.flush()
    srcfile.close()
    outfile.close()

def load_program(bin: str, memory):
    file = open(bin, "rb")
    prog = file.read()
    file.close()
    if len(prog) >= len(memory):
        raise ValueError("program too big")
    for idx, val in enumerate(prog):
        memory[idx] = val