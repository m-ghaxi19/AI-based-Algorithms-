import random

#Complex/Advanced AI Code Algorithm 

def advanced_credit_brain(loan_info):
    """
    Advanced rules with multiple factors and weighted decision-making
    Considers combinations of attributes for better accuracy
    """
    age, income, loan_amount, credit_history, employment = loan_info
    
    # Calculating the risk score 
    risk_score = 0
    
    # Factor 1: History of Credit 
    if credit_history == 'bad':
        risk_score += 40
    else:
        risk_score -= 10
    
    # Factor 2: Level of Income
    if income == 'low':
        risk_score += 30
    elif income == 'medium':
        risk_score += 10
    else:  # high income
        risk_score -= 10
    
    # Factor 3: Status of Employment
    if employment == 'unemployed':
        risk_score += 20
    elif employment == 'self-employed':
        risk_score += 5
    else:  # employed
        risk_score -= 5
    
    # Factor 4: Ratio of Loan to Income
    if income == 'low' and loan_amount > 10000:
        risk_score += 25
    elif income == 'medium' and loan_amount > 25000:
        risk_score += 15
    elif income == 'high' and loan_amount > 40000:
        risk_score += 10
    
    # Factor 5: Age of consideration 
    if age < 25 and loan_amount > 20000:
        risk_score += 10
    elif age > 55 and loan_amount > 30000:
        risk_score += 5
    
    # RULE 1: Critical High Risk, rejects immediately
    if credit_history == 'bad' and (income == 'low' or loan_amount > 15000):
        return 'high'
    
    # RULE 2: Unemployed, with significant debt
    if employment == 'unemployed' and loan_amount > 3000:
        return 'high'
    
    # RULE 3: Low income, with any considerable loan
    if income == 'low' and loan_amount > 5000:
        return 'high'
    
    # RULE 4: Perfect candidate, showing low risk 
    if credit_history == 'good' and income == 'high' and employment == 'employed' and loan_amount < 15000:
        return 'low'
    
    # RULE 5: Good candidate, with manageable debt
    if credit_history == 'good' and income in ['medium', 'high'] and loan_amount < 5000:
        return 'low'
    
    # RULE 6: Decent candidate, showing acceptable risk
    if credit_history == 'good' and employment in ['employed', 'self-employed'] and income != 'low':
        return 'low'
    
    # RULE 7: 
    if risk_score >= 50:
        return 'high'
    elif risk_score <= 20:
        return 'low'
    else:
        return 'medium'



# Generation of Dataset 

def generate_advanced_credit_data(filename='credit_advanced.data', size=1000):
    """Generate more realistic synthetic credit dataset with correlations"""
    print("Generating advanced dataset with realistic patterns")
    random.seed(42) 
    
    with open(filename, 'w') as file:
        for i in range(size):
            # Generating correlating attributes
            age = random.randint(18, 65)
            
            # Income tends to increase with age
            if age < 25:
                income = random.choices(['low', 'medium', 'high'], weights=[0.5, 0.4, 0.1])[0]
            elif age < 40:
                income = random.choices(['low', 'medium', 'high'], weights=[0.2, 0.5, 0.3])[0]
            else:
                income = random.choices(['low', 'medium', 'high'], weights=[0.15, 0.35, 0.5])[0]
            
            # Loan amount correlates with income
            if income == 'low':
                loan_amount = random.randint(1000, 15000)
            elif income == 'medium':
                loan_amount = random.randint(5000, 30000)
            else:
                loan_amount = random.randint(10000, 50000)
            
            # Credit history correlates with age and income
            if age > 35 and income in ['medium', 'high']:
                credit_history = random.choices(['good', 'bad'], weights=[0.75, 0.25])[0]
            else:
                credit_history = random.choices(['good', 'bad'], weights=[0.6, 0.4])[0]
            
            # Status of Employment
            if age < 22:
                employment = random.choices(['employed', 'unemployed', 'self-employed'], weights=[0.4, 0.5, 0.1])[0]
            else:
                employment = random.choices(['employed', 'unemployed', 'self-employed'], weights=[0.7, 0.1, 0.2])[0]
            
            # Generating risk label using the rules 
            temp_risk = advanced_credit_brain([age, income, loan_amount, credit_history, employment])
            
            
            if random.random() < 0.07:
                risk = random.choice(['low', 'medium', 'high'])
            else:
                risk = temp_risk
            
          
            file.write(f"{age},{income},{loan_amount},{credit_history},{employment},{risk}\n")
    
    print(f"✓ Created {size} loan applications in '{filename}'\n")



# Calculation of Advanced

def calculate_advanced_metrics(predictions):
    """Calculate precision, recall, F1-score for each class"""
    classes = ['low', 'medium', 'high']
    metrics = {}
    
    for cls in classes:
        tp = predictions[cls]['correct']
        fp = sum(predictions[c]['predicted_as'][cls] for c in classes if c != cls)
        fn = sum(predictions[cls]['predicted_as'][c] for c in classes if c != cls)
        
        precision = tp / (tp + fp) if (tp + fp) > 0 else 0
        recall = tp / (tp + fn) if (tp + fn) > 0 else 0
        f1 = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0
        
        metrics[cls] = {
            'precision': precision,
            'recall': recall,
            'f1': f1
        }
    
    return metrics



# Confusion Matrix

def print_confusion_matrix(predictions):
    """Display confusion matrix"""
    classes = ['low', 'medium', 'high']
    
    print("\n" + "="*60)
    print("CONFUSION MATRIX")
    print("="*60)
    print(f"{'Actual →':<12} | {'Low':<10} | {'Medium':<10} | {'High':<10}")
    print("-"*60)
    
    for actual in classes:
        row = f"{actual.capitalize():<12} |"
        for predicted in classes:
            count = predictions[actual]['predicted_as'][predicted]
            row += f" {count:<10} |"
        print(row)
    print("="*60)



# Execution 


# Generating the advanced dataset
generate_advanced_credit_data('credit_advanced.data', 1000)

# Displays the rules
print("="*60)
print("ADVANCED CREDIT RISK AI - RULE-BASED SYSTEM")
print("="*60)
print("\nRULE SET:")
print("  Rule 1: Bad credit + (low income OR large loan) → HIGH RISK")
print("  Rule 2: Unemployed + loan > $3,000 → HIGH RISK")
print("  Rule 3: Low income + loan > $5,000 → HIGH RISK")
print("  Rule 4: Perfect profile (good credit + high income + employed + small loan) → LOW RISK")
print("  Rule 5: Good credit + decent income + loan < $5,000 → LOW RISK")
print("  Rule 6: Good credit + employed/self-employed + not low income → LOW RISK")
print("  Rule 7: Risk score based decision for edge cases\n")

# Initializing  tracking
correct = 0
total = 0
predictions = {
    'low': {'correct': 0, 'total': 0, 'predicted_as': {'low': 0, 'medium': 0, 'high': 0}},
    'medium': {'correct': 0, 'total': 0, 'predicted_as': {'low': 0, 'medium': 0, 'high': 0}},
    'high': {'correct': 0, 'total': 0, 'predicted_as': {'low': 0, 'medium': 0, 'high': 0}}
}

# Testing the AI Algorithm 
print("="*60)
print("EVALUATING MODEL...")
print("="*60)

with open('credit_advanced.data', 'r') as file:
    for line in file:
        parts = line.strip().split(',')
        
        if len(parts) >= 6:
            
            age = int(parts[0])
            income = parts[1]
            loan_amount = int(parts[2])
            credit_history = parts[3]
            employment = parts[4]
            real_answer = parts[5]
            
            # Runing the AI
            my_answer = advanced_credit_brain([age, income, loan_amount, credit_history, employment])
            
            # Tracking the results
            total += 1
            predictions[real_answer]['total'] += 1
            predictions[real_answer]['predicted_as'][my_answer] += 1
            
            if my_answer == real_answer:
                correct += 1
                predictions[real_answer]['correct'] += 1

# Calculating the overall accuracy
accuracy = (correct / total) * 100

# Displaying the overall results
print("\n" + "="*60)
print("OVERALL RESULTS")
print("="*60)
print(f"Total Predictions:  {total}")
print(f"Correct:            {correct}")
print(f"Incorrect:          {total - correct}")
print(f"Overall Accuracy:   {accuracy:.2f}%")
print("="*60)

# Displaying the per-class performance
print("\n" + "="*60)
print("PERFORMANCE BY RISK CLASS")
print("="*60)
print(f"{'Class':<10} | {'Total':<8} | {'Correct':<8} | {'Accuracy':<10}")
print("-"*60)

for risk_type in ['low', 'medium', 'high']:
    if predictions[risk_type]['total'] > 0:
        class_accuracy = (predictions[risk_type]['correct'] / predictions[risk_type]['total']) * 100
        print(f"{risk_type.capitalize():<10} | {predictions[risk_type]['total']:<8} | {predictions[risk_type]['correct']:<8} | {class_accuracy:.1f}%")

print("="*60)

# Displaying the confusion matrix
print_confusion_matrix(predictions)

# Calculating and displaying the advanced metrics
metrics = calculate_advanced_metrics(predictions)

print("\n" + "="*60)
print("ADVANCED METRICS (Precision, Recall, F1-Score)")
print("="*60)
print(f"{'Class':<10} | {'Precision':<12} | {'Recall':<12} | {'F1-Score':<12}")
print("-"*60)

for risk_type in ['low', 'medium', 'high']:
    m = metrics[risk_type]
    print(f"{risk_type.capitalize():<10} | {m['precision']:.3f} ({m['precision']*100:.1f}%) | {m['recall']:.3f} ({m['recall']*100:.1f}%) | {m['f1']:.3f} ({m['f1']*100:.1f}%)")

print("="*60)

# Displaying the key insights
print("\n" + "="*60)
print("KEY INSIGHTS")
print("="*60)
high_risk_recall = metrics['high']['recall'] * 100
print(f"✓ High-risk detection rate: {high_risk_recall:.1f}% (Critical for financial safety)")
print(f"✓ System correctly identified {predictions['high']['correct']} out of {predictions['high']['total']} high-risk cases")
print(f"✓ False negatives (missed high-risk): {predictions['high']['total'] - predictions['high']['correct']}")
print(f"✓ False positives (wrongly flagged as high-risk): {predictions['low']['predicted_as']['high'] + predictions['medium']['predicted_as']['high']}")
print("="*60)

print(f"\n✓ Complete! Dataset saved as 'credit_advanced.data'")
