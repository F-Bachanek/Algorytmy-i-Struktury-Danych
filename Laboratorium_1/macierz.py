def transpoze(matrix):
    return [[matrix[j][i] for j in range(matrix.size()[0])] for i in range(matrix.size()[1])] 

class Matrix:
    def __init__(self, arg, filler = 0):
        if type(arg) == tuple:
            row_dim, col_dim = arg
            self.__matrix = [[filler for i in range(col_dim)] for j in range(row_dim)]
        else:
            self.__matrix = arg

    def size(self):
       return len(self.__matrix), len(self.__matrix[0])

    def __getitem__(self, index: int):
        return self.__matrix[index]

    def __add__(self, other):
        if other.size() != self.size():
            raise ValueError

        row_dim, col_dim = self.size()
        matrix = [[other[i][j] + self[i][j] for j in range(col_dim)] for i in range(row_dim)]

        return Matrix(matrix)
    
    def __mul__(self, other):
        if self.size()[1] != other.size()[0]:
            raise ValueError('Invalid inner dimensions!')
        
        n, k = self.size()
        k, m = other.size()

        def auxiliary_sum(i, j):
            val = 0
            for index in range(k):
                val += self.__matrix[i][index] * other.__matrix[index][j]
            return val

        matrix = [[auxiliary_sum(i, j) for j in range(m)] for i in range(n)] 

        return Matrix(matrix)

    def __str__(self):
        result = ''
        for i in range(len(self.__matrix)):
            string = '|'
            for j in range(len(self.__matrix[0])):
                string += f'{self.__matrix[i][j]} '
            result += string[:-1] + '|\n'
        return result[:-1]

#Część testowa
m1 = Matrix([[1, 0, 2], [-1, 3, 1]])
m2 = Matrix((2, 3), 1)
m3 = Matrix([[3, 1], [2, 1], [1, 0]])

print(f'Wynik transpozycji macierzy m1:\n{Matrix(transpoze(m1))}')    
print(f'Wynik działania dodawania m1 i m2:\n{m1 + m2}')
print(f'Wynik mnożenia m1 i m3:\n{m1 * m3}')
