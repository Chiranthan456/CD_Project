# Compiler Design Mini Project
## Lexical Analyzer and LL(1) Parser for a Hypothetical Language

## Overview
This project implements the basic front-end phases of a compiler for a hypothetical programming language. The program demonstrates how a compiler processes a source program using **Lexical Analysis** and **Syntax Analysis**.

The hypothetical program used in this project finds the largest of three numbers using conditional (if) statements.

This project helps in understanding the fundamental concepts of compiler design such as tokenization, grammar validation, parsing techniques, and syntax error detection.

---

## Objectives

The main objectives of this project are:

• To design a Lexical Analyzer  
• To generate tokens from source code  
• To construct symbol tables  
• To define Context Free Grammar (CFG)  
• To compute FIRST and FOLLOW sets  
• To simulate LL(1) parsing  
• To detect lexical and syntax errors  

---

## Features

### Lexical Analyzer
• Identifies keywords, identifiers, operators and symbols  
• Generates token table  
• Creates symbol tables  
• Detects invalid characters  

### Syntax Analyzer
• Uses CFG rules
• Computes FIRST set
• Computes FOLLOW set
• Creates parsing table
• Validates syntax

### Error Detection
The compiler detects:

• Missing semicolon  
• begin-end mismatch  
• Parenthesis mismatch  
• Invalid symbols  
• Incorrect syntax structure  

---

## Technologies Used

Programming Language:
Python 3

Libraries:
re (Regular Expressions)  
tabulate (Table formatting)

Concepts Used:
Lexical Analysis  
Syntax Analysis  
Context Free Grammar  
LL(1) Parsing  

---

## Project Structure

compiler_project.py → Main program  
README.md → Documentation  

---

## Installation and Execution

### Step 1 Install Python
Download Python:
https://www.python.org

Check installation:

python --version

### Step 2 Install required library

pip install tabulate

### Step 3 Run program

python compiler_project.py

---

## Input Program

Example hypothetical language program:

int main()
begin

int n1, n2, n3;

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

---

## Output Generated

The program produces:

### Token Table
Shows token type, lexeme and token ID.

### Symbol Tables
Keywords table  
Identifiers table  

### Grammar
Shows CFG production rules.

### FIRST Set
Shows possible starting symbols.

### FOLLOW Set
Shows valid following symbols.

### Parsing Table
Shows LL(1) parsing decisions.

### Parsing Result

Success case:

Parsing completed successfully  
Program is syntactically correct  

Error case example:

Parsing failed  
Syntax Error : Missing semicolon  

---

## Types of Errors Detected

### Lexical Errors

Example:
int n1 @ n2;

Output:
Lexical Error : Invalid symbol -> @

### Syntax Errors

Missing semicolon:
printf(n1)

Output:
Parsing failed  
Syntax Error : Missing semicolon  

Missing end:

Output:
Parsing failed  
Syntax Error : begin-end mismatch  

Parenthesis mismatch:

Output:
Parsing failed  
Syntax Error : parenthesis mismatch  

---

## Grammar Used

program → int main() begin decl stmt_list end

decl → int var_list ;

var_list → id , var_list  
var_list → id  

stmt_list → stmt stmt_list  
stmt_list → ε  

stmt → if_stmt  
stmt → print_stmt  

if_stmt → if(expr relop expr) begin print_stmt end  

print_stmt → printf(id);  

expr → id  

relop → > | < | >= | <= | ==  

---

## FIRST Sets

FIRST(program) = int  
FIRST(decl) = int  
FIRST(stmt) = if , printf  
FIRST(if_stmt) = if  
FIRST(print_stmt) = printf  
FIRST(expr) = id  

---

## FOLLOW Sets

FOLLOW(program) = $  
FOLLOW(stmt_list) = end  
FOLLOW(stmt) = if , end  
FOLLOW(expr) = relop , )  

---

## Learning Outcomes

Through this project we learned:

• How compilers process source code  
• Tokenization process  
• How symbol tables work  
• Context Free Grammar design  
• FIRST and FOLLOW computation  
• LL(1) parsing basics  
• Syntax error detection  

---

## Future Enhancements

This project can be improved by adding:

• Complete LL(1) stack based parsing  
• Semantic analysis  
• Intermediate code generation  
• Code optimization  
• GUI based compiler  
• Support for loops and functions  
• Better error reporting with line numbers  

---

## Applications

This project helps in understanding:

Compiler Design  
Programming Language Processing  
Static Code Analysis  
Language Parsing  
Interpreter Design  

---

## Author

Chiranthan H  
Computer Science Engineering Student  
Aspiring Software Engineer  

---

## References

GeeksforGeeks Compiler Design  
Javatpoint Compiler Tutorial  
Python Documentation  
Aho Ullman Compiler Design Book  

---

## Conclusion

This project successfully demonstrates the working of a simple compiler front-end. The lexical analyzer identifies tokens and builds symbol tables. The parser verifies the syntax using CFG and LL(1) parsing concepts. Error detection ensures that invalid programs are rejected. This project provides a strong foundation in compiler design fundamentals.

---

## License

This project is developed for educational purposes.
