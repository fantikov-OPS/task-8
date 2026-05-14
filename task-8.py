from random import randint


list_a = [i for i in range(5)]
list_b=[]
for i in range(5):
    list_b.append(i)
#--
list_c = [i**2 for i in [1,2,3,4]]

#--
list_d = ['slovo', 'vtoroe', 'tret\'e']
list_d_reversed = [s[::-1] for s in list_d]

#--
names = ['Max', 'Helen', 'Alex', 'Misha']
new_names = [name for name in names if 'a' in name ]
new_names = []
for name in names:
    if 'a' in name:
        new_names.append(name)

#---
cars = [
    {'serial': 'SN-1001', 'year': 1998},
    {'serial': 'SN-1002', 'year': 2005},
    {'serial': 'SN-1003', 'year': 2018},
    {'serial': 'SN-1004', 'year': 2020},
]
N = 2006
cars_after_year = [car for car in cars if car['year'] > N]
#---
n = 3 
matrx = [[randint(1,9) for j in range(n)] for i in range(n)]

#---
old_dict = {'aa': 1, 'b': 2, 'cccc': 3}
new_dict = {key + str(len(key)) : val for key, val in old_dict.items()}
#---
new_dict={val:key for key, val in old_dict.items()}

new_dict = {}
for key, val in old_dict.items():
    new_dict[val]=key


def count_numbers(numbers):
    return {x: sum(1 for n in numbers if n == x) for x in set(numbers)}


nums_list = [1, 3, 2, 1, 3, 3, 5, 1]
frequency = count_numbers(nums_list)


#--
#print(old_dict.get('aa'))
#print(old_dict.get('laswd', 'raz'))
#print('aa' in old_dict)
#print('aaadw' in old_dict)
#print(old_dict['aa'])
#print(frequency)
#print(old_dict['awd'])
#--

def count_numbers(numbers):
    return {x: sum(1 for n in numbers if n == x) for x in set(numbers)}


def count_numbers(numbers):
    counts = {}
    for x in numbers:
        counts[x] = counts.get(x, 0) + 1
    return counts


from math import sqrt

def make_math(num):
    return (num**0.5 + num) / 2


def search_two(b,a):
    return (-(b) + a**0.5)/2*a, (-(b) - a**0.5)/2*a

def search_one(b,a):
    return (-b)/(2*a)

def search_D(b:int,a:int,c:int) -> int:
    return b**2 - 4*a*c

def count_throot(d):
    if d > 0:
        return 2 
    elif d == 0:
        return 1
    else:
        return None


def is_power_n(k, n):
    if k <= 0 or n <= 1:
        return False
    t = k
    while t % n == 0:
        t //= n
    return t == 1

def main():
    N = 3
    ten_nums = [1, 3, 9, 27, 10, 81, 5, 30, 243, 15]
    powers_of_N = sum(1 for x in ten_nums if is_power_n(x, N))
    print(powers_of_N)
    #A,B,C = -5, 1, 6
    #D = search_D(A,B,C)
    #contt = count_throot(D)
    #if contt == 2:
    #    one, two = search_two(B,A)
    #    print(f'one - {one}, two {two}')
    #elif contt == 0:
    #    one = search_one(B,A)
    #    print(f'One - {one}')
    #else:
    #    print(None)

if __name__ == '__main__':
    main()
