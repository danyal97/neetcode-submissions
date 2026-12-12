class Solution:
    def getSum(self, a: int, b: int) -> int:


      
        if (a < 0 or b < 0) and (not (a < 0 and b < 0)):
            needs_negative = False

            if a < 0 and b >=0 and (-1) * a > b:
                needs_negative = True
            elif b < 0 and a>=0 and (-1) * b > a:
                needs_negative = True
            
            if a < 0:
                a = a * (-1)
            if b < 0:
                b = b * (-1)
            
            a, b = min(a,b), max(a,b)
            bin_a = []
            bin_b = []

            while a > 0:
                bin_a = bin_a + [a%2]
                a = a // 2
            
            while b > 0:
                bin_b = bin_b + [b%2] 
                b = b // 2
            
            ans = []
            print(bin_a,bin_b, needs_negative)


            i = 0
            carry = 0
            ln_a = len(bin_a)
            ln_b = len(bin_b)

            while i < max(ln_a,ln_b):
                if i < ln_a and i < ln_b:
                    if bin_b[i] == 1 and bin_a[i] == 1:
                        ans.append(0)
                    elif bin_b[i] == 0 and bin_a[i] == 1:
                        ti = i

                        while ti < ln_b and bin_b[ti] !=1:
                            bin_b[ti] = 1
                            ti+=1
                        bin_b[ti] = 0

                        ans.append(1)
                    elif bin_b[i] == 1 and bin_a[i] == 0:
                        ans.append(1)
                    elif bin_b[i] == 2 and bin_a[i] == 1:
                        ans.append(1)

                    elif bin_b[i] == 0 and bin_a[i] == 0:
                        ans.append(0)
                elif i < ln_b:
                    ans.append(bin_b[i])
                i+=1

            print(ans)
            final_ans = 0

            for i in range(0,len(ans)):
                if ans[i] == 1:
                    final_ans+=(2**i)
            
            if needs_negative:
                final_ans*=(-1)
            return(final_ans)

        elif (a >= 0 and b>=0) or (a < 0 and b < 0):

            needs_negative = False
            if a < 0 and b < 0:
                needs_negative = True
                a = a * (-1)
                b = b * (-1)

            bin_a = []
            bin_b = []

            while a > 0:
                bin_a = bin_a + [a%2]
                a = a // 2
            
            while b > 0:
                bin_b = bin_b + [b%2] 
                b = b // 2
            
            ans = []

            i = 0
            carry = 0
            ln_a = len(bin_a)
            ln_b = len(bin_b)

            while i < max(ln_a,ln_b):
                if i < ln_a and i < ln_b:
                    if carry == 0:
                        if bin_a[i] == 0 and bin_b[i] == 0:
                            ans.append(0)
                        elif bin_a[i] == 1 and bin_b[i] == 1:
                            ans.append(0)
                            carry = 1
                        else:
                            ans.append(1)
                        
                    elif carry == 1:
                        if bin_a[i] == 0 and bin_b[i] == 0:
                            ans.append(1)
                            carry = 0
                        elif bin_a[i] == 1 and bin_b[i] == 1:
                            ans.append(1)
                        else:
                            ans.append(0)
                elif i < ln_a:
                    if carry == 0:
                        if bin_a[i] == 0:
                            ans.append(0)
                        elif bin_a[i] == 1:
                            ans.append(1)
                    elif carry == 1:
                        if bin_a[i] == 0:
                            ans.append(1)
                            carry = 0
                        elif bin_a[i] == 1:
                            ans.append(0)
                            carry = 1
                
                elif i < ln_b:
                    if carry == 0:
                        if bin_b[i] == 0:
                            ans.append(0)
                        elif bin_b[i] == 1:
                            ans.append(1)
                    elif carry == 1:
                        if bin_b[i] == 0:
                            ans.append(1)
                            carry = 0
                        elif bin_b[i] == 1:
                            ans.append(0)
                            carry = 1

                i+=1
            if carry == 1:
                ans.append(1)
            final_ans = 0

            for i in range(0,len(ans)):
                if ans[i] == 1:
                    final_ans+=(2**i)
            
            if needs_negative:
                final_ans*=(-1)
            return(final_ans)