import computer
from argparse import ArgumentParser

def main():
    argparser = ArgumentParser("bcc")
    argparser.add_argument("-i", "--input", help="Input file")
    argparser.add_argument("-c", "--compile", help="Compile program", default=False, action="store_true")
    argparser.add_argument("-o", "--output", help="Output file(for compilation)")
    args = argparser.parse_args()
    if not args.input:
        print("Missing input file!")
        return
    if args.compile:
        out = args.output if args.output else args.input+".bin"
        computer.compile(args.input, out)
        return
    memory = [0 for _ in range(2**8)]
    computer.load_program(args.input, memory)
    computer.run_prog(memory)
    

if __name__ == '__main__':
    main()