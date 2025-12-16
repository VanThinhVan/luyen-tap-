def fibonacci_vo_tan():
    a, b = 0, 1         
    while True:          
        yield a          
        a, b = b, a + b  
may_tao_fibo = fibonacci_vo_tan() 


print(next(may_tao_fibo))  # In ra: 0
print(next(may_tao_fibo))  # In ra: 1
print(next(may_tao_fibo))  # In ra: 1
print(next(may_tao_fibo))  # In ra: 2
print(next(may_tao_fibo))  # In ra: 3