# ============================================================
# Day 3 - Dirty Data Cleanup
# Phase 1: Core Python
# ============================================================
# Objective:
# Clean and standardize a collection of poorly formatted
# employee records using only built-in Python functionality.
#
# Tasks:
# 1. Split each record into name, department, and salary.
# 2. Remove leading, trailing, and excessive internal whitespace.
# 3. Standardize employee names to title case.
# 4. Standardize departments to lowercase.
# 5. Convert salaries to integers.
# 6. Generate emails (firstname.lastname@company.com).
# 7. Store each employee as a dictionary.
# 8. Sort employees by salary descending using a lambda.
# 9. Return the cleaned and sorted list of dictionaries.
#
# Bonus:
# Sort by department ascending and salary descending within
# each department using a single lambda function.
#
# Concepts Practiced:
# - String manipulation
# - Nested loops and conditional statements
# - Lists and dictionaries
# - Tuple unpacking
# - Type conversion
# - F-strings
# - Lambda functions and sorting
# ============================================================


employees = [
    "  jOHN smith | SALES | 65000 ",
    "SARAH JOHNSON| engineering |85000",
    " mike  brown | Finance | 72000",
    "EMILY DAVIS | engineering|92000 ",
    " james wilson| SALES |58000",
    " Olivia Taylor | finance |78000"
]


def clean_employees(empl):

    output = []

    for line in empl:
        #Split
        split_line = line.split(sep="|")

        clean_line = {}
        
        for idx in range(len(split_line)):

            if idx == 0: #name
                element = split_line[idx].strip().title()

                #ensure only one space between first and last
                name_list = element.split()
                element = " ".join(name_list)
                clean_line["name"] = element
                
            elif idx == 1: #department
                element = split_line[idx].strip().lower()
                clean_line["department"] = element
            
            elif idx == 2: #salary
                element = int(split_line[idx])
                clean_line["salary"] = element

                #build email
                first, last = clean_line["name"].split()
                clean_line["email"] = f"{first.lower()}.{last.lower()}@company.com"
                
            else:
                continue

        output.append(clean_line)
 

    #sort the employees 

    output  = sorted(output, key=lambda x:x["salary"], reverse=True)



    return output




output  = clean_employees(employees)
print(output)