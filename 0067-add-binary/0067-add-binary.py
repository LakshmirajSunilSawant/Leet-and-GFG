class Solution:
    def addBinary(self, a, b):
        sum = bin(int(str(a),2) + int(str(b),2))
        
        return sum[2:]
        