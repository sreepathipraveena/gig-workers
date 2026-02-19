"""
Utility functions for income risk calculations
"""
import statistics
from decimal import Decimal
from typing import List, Dict, Tuple


def calculate_mean(amounts: List[float]) -> float:
    """
    Calculate the mean (average) of income amounts
    
    Args:
        amounts: List of income amounts
        
    Returns:
        Mean value as float, or 0.0 if list is empty
    """
    if not amounts or len(amounts) == 0:
        return 0.0
    return statistics.mean(amounts)


def calculate_std_dev(amounts: List[float]) -> float:
    """
    Calculate the standard deviation of income amounts
    
    Args:
        amounts: List of income amounts
        
    Returns:
        Standard deviation as float, or 0.0 if less than 2 values
    """
    if not amounts or len(amounts) < 2:
        return 0.0
    return statistics.stdev(amounts)


def calculate_volatility(mean: float, std_dev: float) -> float:
    """
    Calculate volatility percentage
    
    Formula: Volatility = (Std Dev / Mean) * 100
    
    Args:
        mean: Mean income value
        std_dev: Standard deviation of income
        
    Returns:
        Volatility percentage as float
    """
    if mean == 0:
        return 0.0
    return (std_dev / mean) * 100


def get_risk_category(volatility: float) -> Tuple[str, str]:
    """
    Determine risk category based on volatility percentage
    
    Categories:
        < 20% = Low (Green)
        20-40% = Medium (Orange)
        >= 40% = High (Red)
    
    Args:
        volatility: Volatility percentage
        
    Returns:
        Tuple of (category_name, color_class)
    """
    if volatility < 20:
        return ("Low", "success")
    elif volatility < 40:
        return ("Medium", "warning")
    else:
        return ("High", "danger")


def get_loan_eligibility(risk_category: str) -> int:
    """
    Get loan eligibility amount based on risk category
    
    Low → $50,000
    Medium → $25,000
    High → $10,000
    
    Args:
        risk_category: Risk category name
        
    Returns:
        Loan eligibility amount as integer
    """
    loan_amounts = {
        "Low": 50000,
        "Medium": 25000,
        "High": 10000
    }
    return loan_amounts.get(risk_category, 0)


def calculate_income_statistics(incomes: List) -> Dict:
    """
    Calculate all income statistics for a user
    
    Args:
        incomes: List of Income model objects
        
    Returns:
        Dictionary containing all calculated statistics
    """
    if not incomes or len(incomes) == 0:
        return {
            'mean': 0.0,
            'std_dev': 0.0,
            'volatility': 0.0,
            'risk_category': 'N/A',
            'risk_color': 'secondary',
            'loan_eligibility': 0,
            'count': 0
        }
    
    # Convert Decimal amounts to float for calculations
    amounts = [float(income.amount) for income in incomes]
    
    # Calculate statistics
    mean = calculate_mean(amounts)
    std_dev = calculate_std_dev(amounts)
    volatility = calculate_volatility(mean, std_dev)
    risk_category, risk_color = get_risk_category(volatility)
    loan_eligibility = get_loan_eligibility(risk_category)
    
    return {
        'mean': round(mean, 2),
        'std_dev': round(std_dev, 2),
        'volatility': round(volatility, 2),
        'risk_category': risk_category,
        'risk_color': risk_color,
        'loan_eligibility': loan_eligibility,
        'count': len(incomes)
    }


def simulate_income_drop(current_amount: float, drop_percentage: float = 30.0) -> Dict:
    """
    Simulate what happens if income drops by a certain percentage
    
    Args:
        current_amount: Current month's income
        drop_percentage: Percentage drop to simulate (default 30%)
        
    Returns:
        Dictionary with simulation results
    """
    drop_amount = current_amount * (drop_percentage / 100)
    new_amount = current_amount - drop_amount
    
    return {
        'original': round(current_amount, 2),
        'drop_percentage': drop_percentage,
        'drop_amount': round(drop_amount, 2),
        'new_amount': round(new_amount, 2)
    }

