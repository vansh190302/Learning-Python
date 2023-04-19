# FUNCTION CACHING
from functools import lru_cache as lru
import time

@lru(maxsize=None)
def fx(n):
    time.sleep(3)
    return n**2

a = fx(2)
print(a)
b = fx(5)
print(b)
c = fx(11)
print(c)
a = fx(2)
print(a)
b = fx(5)
print(b)
c = fx(11)
print(c)
