#!/usr/bin/env python3
"""
Generate a list of 1000 sample product IDs for each retailer.
For Amazon: uses ASIN pattern (B0 + 5 digits)
For Walmart: uses numeric item IDs
For Target: uses 8-digit TCINs
"""

def generate_amazon_asins(count=1000):
    return [f"B0{i:05d}" for i in range(count)]

def generate_walmart_ids(count=1000):
    return [str(10000000 + i) for i in range(count)]

def generate_target_tcins(count=1000):
    return [str(50000000 + i) for i in range(count)]

if __name__ == "__main__":
    amazon_asins = generate_amazon_asins(10)
    walmart_ids = generate_walmart_ids(10)
    target_tcins = generate_target_tcins(10)
    
    print("Sample Amazon ASINs:", amazon_asins[:5])
    print("Sample Walmart IDs:", walmart_ids[:5])
    print("Sample Target TCINs:", target_tcins[:5])
