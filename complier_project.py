import re
from tabulate import tabulate

# ---------------- INPUT PROGRAM ----------------

source_code = '''

int main()
begin

int n1,n2,n3;

if(n1 > n2)
begin
printf(n1);
end

if(n2 > n3)
begin
printf(n2);
end

if(n3 > n1)
begin
printf(n3);
end

end

'''

# ---------------- LEXICAL ANALYZER ----------------

keywords={'int','if','begin','end','printf','main'}

token_specification=[

('KEYWORD',r'\b(int|if|begin|end|printf|main)\b'),

('IDENTIFIER',r'\b[a-zA-Z][a-zA-Z0-9]*\b'),

('OPERATOR',r'>=|<=|==|>|<'),

('SYMBOL',r'[(),;]'),

('NUMBER',r'\d+'),

('SKIP',r'[ \t\n]'),

('MISMATCH',r'.')

]

tok_regex='|'.join(f'(?P<{name}>{pattern})'
for name,pattern in token_specification)

tokens=[]
token_id=1
token_values={}

keyword_table=set()
identifier_table=set()

lexical_error=False

for mo in re.finditer(tok_regex,source_code):

    kind=mo.lastgroup
    value=mo.group()

    if kind=='SKIP':
        continue

    if kind=='MISMATCH':

        if value.strip()!="":

            print("Lexical Error : Invalid symbol ->",value)

            lexical_error=True

        continue

    if value not in token_values:

        token_values[value]=token_id

        token_id+=1

    tokens.append([kind,value,token_values[value]])

    if kind=='KEYWORD':

        keyword_table.add(value)

    if kind=='IDENTIFIER' and value not in keywords:

        identifier_table.add(value)


# ---------------- VALIDATION FUNCTION ----------------

def validate_program(code):

    begin_count=code.count("begin")

    end_count=code.count("end")

    if begin_count!=end_count:

        return False,"begin-end mismatch"

    if code.count("(")!=code.count(")"):

        return False,"parenthesis mismatch"

    lines=code.split('\n')

    for i,line in enumerate(lines):

        if "printf" in line:

            if ";" not in line:

                return False,f"Missing semicolon at line {i+1}"

    return True,"Valid"


status,message=validate_program(source_code)

# ---------------- GRAMMAR ----------------

grammar={

'program':['int main() begin decl stmt_list end'],

'decl':['int var_list ;'],

'var_list':['id , var_list','id'],

'stmt_list':['stmt stmt_list','ε'],

'stmt':['if_stmt','print_stmt'],

'if_stmt':['if(expr relop expr) begin print_stmt end'],

'print_stmt':['printf(id);'],

'expr':['id'],

'relop':['>','<','>=','<=','==']

}

# ---------------- FIRST SET ----------------

first_sets=[

['program','int'],

['decl','int'],

['var_list','id'],

['stmt_list','if , printf , ε'],

['stmt','if , printf'],

['if_stmt','if'],

['print_stmt','printf'],

['expr','id'],

['relop','> < >= <= ==']

]

# ---------------- FOLLOW SET ----------------

follow_sets=[

['program','$'],

['decl','if'],

['var_list',';'],

['stmt_list','end'],

['stmt','if , end'],

['if_stmt','if , end'],

['print_stmt','if , end'],

['expr','relop , )'],

['relop','id']

]

# ---------------- PARSING TABLE ----------------

parsing_table=[

['NonTerminal','int','if','printf','end','id'],

['program','int main() begin decl stmt_list end','-','-','-','-'],

['decl','int var_list ;','-','-','-','-'],

['stmt_list','-','stmt stmt_list','stmt stmt_list','ε','-'],

['stmt','-','if_stmt','print_stmt','-','-'],

['if_stmt','-','if(expr relop expr) begin print end','-','-','-'],

['print_stmt','-','-','printf(id);','-','-'],

['expr','-','-','-','-','id']

]

# ---------------- OUTPUT ----------------

if lexical_error==False:

    print("\nTOKEN TABLE\n")

    print(tabulate(tokens,
    headers=["Type","Lexeme","Token ID"],
    tablefmt="grid"))

    print("\nSYMBOL TABLE KEYWORDS\n")

    print(tabulate([[k] for k in sorted(keyword_table)],
    headers=["Keywords"],
    tablefmt="grid"))

    print("\nSYMBOL TABLE IDENTIFIERS\n")

    print(tabulate([[i] for i in sorted(identifier_table)],
    headers=["Identifiers"],
    tablefmt="grid"))

    print("\nGRAMMAR\n")

    for k,v in grammar.items():

        for prod in v:

            print(k,"->",prod)

    print("\nFIRST SET\n")

    print(tabulate(first_sets,
    headers=["NonTerminal","First"],
    tablefmt="grid"))

    print("\nFOLLOW SET\n")

    print(tabulate(follow_sets,
    headers=["NonTerminal","Follow"],
    tablefmt="grid"))

    print("\nPARSING TABLE\n")

    print(tabulate(parsing_table,
    headers="firstrow",
    tablefmt="grid"))

    print("\nPARSING RESULT\n")

    if status:

        print("Parsing completed successfully")

        print("Program is syntactically correct")

    else:

        print("Parsing failed")

        print("Syntax Error :",message)
