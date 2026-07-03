import time
import random
import string

def naive_search(text,pattern):
    n ,m = len(text), len(pattern)
    matches, comparisons =[] ,-0
    for i in range(n -m + 1):
        j =0
        while j<m:
            comparisons += 1
            if text[i+j] != pattern[j]:
                break
            j += 1
            if j ==m:
                matches.append(i)
    return matches, comparisons

def compute_lps(pattern):
    m = len(pattern)
    lps = [0] * m
    length, i =0,1
    while i<m:
        if pattern[i] == pattern[length]:
            length +=1
            lps[i] = length
            i+=1
        elif length !=0:
            length = lps[length -1]
        else:
            lps[i] = 0
            i +=1
    return lps

def kmp_search(text, pattern):
    n,m = len(text), len(pattern)
    lps = compute_lps(pattern)
    matches, comparisons =[] , 0
    i = j =0
    while i<n:
        comparisons +=1
        if pattern[j] == text[i]:
            i +=1
            j +=1
        if j == m:
            matches.append(i - j)
            j = lps[j -1]
        elif i<n and pattern[j] != text[i]:
            if j !=0:
                j = lps[j -1]
            else:
                i +=1
    return matches, comparisons

def rabin_karp(text, pattern):
    n,m = len(text), len(pattern)
    d = 256
    q = 101
    h = pow(d, m-1) % q
    p =0
    t =0
    matches, comparisons =[] ,0

    for i in range(m):
        p_hash = (d * p + ord(pattern[i])) % q
        t_hash = (d * t + ord(text[i])) % q
    for s in range(n - m+1):
        if p_hash == t_hash:
            for k in range(m):
                comparisons +=1
                if text[s+k] != pattern[k]:
                    break
            else:
                matches.append(s)
        if s<n - m:
            t_hash = (d * (t_hash - ord(text[s]) * h) + ord(text[s+m])) % q
            if t_hash <0:
                t_hash += q
    return matches, comparisons

text = 'AABAACAADAABAABA'
pattern = 'AABA'
print(f'Text: {text}')
print(f'Pattern: {pattern}')

m1, c1 = naive_search(text, pattern)
m2, c2 = kmp_search(text, pattern)
m3, c3 = rabin_karp(text, pattern)

print(f'\nNaive Search - Matches: {m1}, Comparisons: {c1}')
print(f'KMP Search - Matches: {m2}, Comparisons: {c2}')
print(f'Rabin-Karp Search - Matches: {m3}, Comparisons: {c3}')

text_large = ''.join(random.choices(string.ascii_uppercase, k=10000))
pattern_large = ['AB','ABCD','ABCDAB','ABCDABCD']
print(f'\n{"Pattern":>12} {"Naive":>10} {"KMP":>10} {"Rabin-Karp":>10}')
print('-' * 50)
for p in pattern_large:
    _, c1 = naive_search(text_large, p)
    _, c2 = kmp_search(text_large, p)   
    _, c3 = rabin_karp(text_large, p)
    print(f'{p:>12} {c1:>10} {c2:>10} {c3:>10}')