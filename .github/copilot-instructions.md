# Copilot Instructions - Aula 06 Python Exercises

## Project Overview
This is an **educational Python course workspace** (Aula 06 = Lesson 06) containing basic programming exercises focused on functions and conditional logic. Each file demonstrates single problem-solving scenarios with basic to intermediate difficulty.

## Architecture & Code Patterns

### Exercise Structure
- **File naming**: `ex###.py` or `ex##aula##.py` (e.g., `ex002aula08.py`)
- **Standard pattern**: Define a function → Get user input → Call function → Display result
- **No external dependencies**: Pure Python, only built-in functions

### Function Design Conventions
1. **Single responsibility**: Each function solves one specific problem
   - `dividir()`: Handles division with zero-check
   - `desconto()`: Calculates tiered discounts based on price thresholds
   - `paridade()`: Determines if number is even/odd

2. **Input/Output style**:
   - Functions return string results for display (e.g., `"Aprovado"`, `"R$ 10,00"`)
   - User input via `input()` → convert with `float()` or `int()`
   - Display via f-strings: `print(f"O resultado é: {resultado}")`

3. **Conditional logic patterns**:
   - Range-based conditions with `elif`: see [ex002.py](ex002.py) (age-based ticket pricing)
   - Chained comparisons: `a>b>c` in [ex006.py](ex006.py) for finding maximum
   - Error handling: return error message string (not exceptions) in [ex002aula08.py](ex002aula08.py)

## Critical Developer Workflows

### Running Exercises
- **Command**: `py ex###.py` or `python ex###.py`
- **Expected output**: Interactive prompts for user input, formatted result display
- **Common issue**: Exit code 1 occurs when syntax/runtime errors exist - verify f-string formatting and type conversions

### Testing Patterns
- Manual testing via console input is the primary approach
- Some files show **alternative solutions** within same file (e.g., [ex002.py](ex002.py), [ex005.py](ex005.py))
- Compare outputs between approaches for correctness

## Project-Specific Conventions

1. **Portuguese naming/comments**:
   - Variable names in Portuguese: `preco`, `desconto`, `paridade`
   - Comments explain logic in Portuguese
   - Error messages in Portuguese: `"denominador deve ser diferente de zero"`

2. **String output for business logic**:
   - Don't return raw values; return human-readable strings
   - Format currency: `f"R$ {valor:.2f}"` (2 decimal places)
   - Status messages: `"Aprovado"`, `"Reprovado"`, `"Em recuperação"`

3. **Input type handling**:
   - Use `float()` for numerical input (works for both decimals and integers)
   - Use `int()` when integer-only logic required
   - No input validation in base exercises (advanced topic)

## File Reference Guide
- **Basic conditionals**: [ex001.py](ex001.py), [ex003.py](ex003.py), [ex007.py](ex007.py)
- **Range-based logic**: [ex002.py](ex002.py), [ex005.py](ex005.py)
- **Function design with guards**: [ex002aula08.py](ex002aula08.py)
- **Comparison operators**: [ex006.py](ex006.py)
- **Incomplete/Template**: [ex01aula08.py](ex01aula08.py)

## When Creating New Exercises
- Define function first with clear parameter names
- Include input validation (zero-check, range checks) within function if needed
- Always format output as user-friendly strings
- Include at least one usage example below function definition
- Test by running: `py exXXX.py` and verifying interactive prompts work
