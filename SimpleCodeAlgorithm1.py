import random

#Simple AI Code Algorithm 

def simple_credit_brain(loan_info):
    """simple rules - credit history and income matter most"""
    age, income, loan_amount, credit_history, employment = loan_info
    
    # Rule 1: If Credit is Bad or income is low, shows instant high risk!
    if credit_history == 'bad' or income == 'low':
        return 'high'
    
    # Rule 2: If Credit is Good, income is good and the amount of loan is small, shows low risk 
    if credit_history == 'good' and income in ['medium', 'high'] and loan_amount < 5000:
        return 'low'
    
    # Rule 3: If applicant is Unemployed with a big loan amount, shows high risk
    if employment == 'unemployed' and loan_amount > 3000:
        return 'high'
    
    # Everything else, shows medium risk
    return 'medium'


# Generating synthetic datasets 
def generate_credit_data(filename='credit.data', size=1000):
    """Create a dataset to test our AI"""
    print("Generating dataset...")
    
    with open(filename, 'w') as file:
        for i in range(size):
            age = random.randint(18, 65)
            income = random.choice(['low', 'medium', 'high'])
            loan_amount = random.randint(1000, 50000)
            credit_history = random.choice(['good', 'bad'])
            employment = random.choice(['employed', 'unemployed', 'self-employed'])
            
            # Generating realistic risk analysis based on the rules created
            if credit_history == 'bad' or income == 'low':
                risk = 'high' if random.random() < 0.85 else 'medium'
            elif credit_history == 'good' and income in ['medium', 'high'] and loan_amount < 5000:
                risk = 'low' if random.random() < 0.85 else 'medium'
            elif employment == 'unemployed' and loan_amount > 3000:
                risk = 'high' if random.random() < 0.85 else 'medium'
            else:
                risk = 'medium'
            
            
            file.write(f"{age},{income},{loan_amount},{credit_history},{employment},{risk}\n")
    
    print(f"✓ Created {size} loan applications in '{filename}'\n")


# Generating the data first
generate_credit_data('credit.data', 1000)

# Testing the Simple AI ALgorithm 
print("SIMPLE CREDIT RISK AI RESULTS\n")

# Dislpaying the rules
print("RULES:")
print("Rule 1: Bad credit OR low income → HIGH RISK")
print("Rule 2: Good credit + medium/high income + loan < $5000 → LOW RISK")
print("Rule 3: Unemployed + loan > $3000 → HIGH RISK")
print("Rule 4: Everything else → MEDIUM RISK\n")

# Counting the cases by risk class
correct = 0
total = 0
risk_counts = {'low': {'correct': 0, 'total': 0},
               'medium': {'correct': 0, 'total': 0},
               'high': {'correct': 0, 'total': 0}}

with open('credit.data', 'r') as file:
    for line in file:
        parts = line.strip().split(',')
        
        if len(parts) >= 6:
            # Geting loan info (age, income, loan_amount, credit_history, employment)
            age = int(parts[0])
            income = parts[1]
            loan_amount = int(parts[2])
            credit_history = parts[3]
            employment = parts[4]
            real_answer = parts[5]
            
           
            my_answer = simple_credit_brain([age, income, loan_amount, credit_history, employment])
            
            # Counting the results generated 
            total += 1
            risk_counts[real_answer]['total'] += 1
            
            if my_answer == real_answer:
                correct += 1
                risk_counts[real_answer]['correct'] += 1

# Showing overall results
print("="*50)
accuracy = (correct / total) * 100
print("Correct:", correct, "out of", total)
print("Accuracy:", round(accuracy, 2), "%")
print("="*50)

# Showing results based on risk class
print("\nPERFORMANCE BY RISK CLASS:")
print("-"*50)
for risk_type in ['low', 'medium', 'high']:
    if risk_counts[risk_type]['total'] > 0:
        class_accuracy = (risk_counts[risk_type]['correct'] / risk_counts[risk_type]['total']) * 100
        print(f"{risk_type.upper():8} Risk: {risk_counts[risk_type]['correct']:3}/{risk_counts[risk_type]['total']:3} correct ({class_accuracy:.1f}%)")

print("\n✓ Done! Dataset saved as 'credit.data'")