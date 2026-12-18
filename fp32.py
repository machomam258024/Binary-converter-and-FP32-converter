def binary_converter(k):
    b = [] #이진수 리스트
    z = [] #부호 리스트
    c = int(k)
    d = k - c
    if k >= 0:
        z.append(0) #양수일 때
    else:
        c = -c
        d = -d
        z.append(1) #음수일 때

    if k == 0:
        return [0], z #0이면 [0] 반환
    
    while c != 0:
        b.insert(0, c % 2) #2진수 변환
        c = c // 2

    if d != 0:
        b.append(".") #소수점 표시
    
    while d != 0:
        d *= 2 #소수부 이진수로 변환
        if d >= 1:
            b.append(1)
            d -= 1
        else:
            b.append(0)

    return b , z #이진수, 부호 반환

def fp32_converter(k, z):
    a = [[0], [0]*8, [0]*23] #32비트 리스트
    sum = 0 #지수
    if k == [0]:
        return a #0이면 그대로 반환
    if z[0] == 1:
        a[0][0] = 1 #부호 비트 설정

    if k[0] == ".": #0.xxxxxxx 형태일 때
        for n in range(len(k)):
            if k[n] == 1:
                k.pop(n)    #정규화 시 사라지는 맨 앞의 1 제거
                for g in range(n):
                    k.pop(0)
                break
            sum -=1 #음의 지수            
    else:
        for j in range(len(k)):
                if k[j] == ".":
                    k.pop(j)
                    k.pop(0)    #정규화 시 사라지는 맨 앞의 1 제거
                    break
                sum += 1 #양의 지수
                if j == len(k)-1:
                    k.pop(0)    #정규화 시 사라지는 맨 앞의 1 제거
    if len(k) > 0:
        for i in range(len(a[2])):
            a[2][i] = k[i]  #가수부에 숫자 추가
            if i == len(k)-1:
                break

    if sum > 127:
        return  #오버플로우 방지

    G, non = binary_converter(sum + 127) #지수 이진수 변환
    u = len(a[1])-1
    for h in range(len(G)-1, -1, -1):
        a[1][u] = G[h]  #지수부에 숫자 추가
        u -= 1

    return a    #단정밀도 부동소수점 반환

A, B = binary_converter(float(input()))
print(A)
print(fp32_converter(A, B))