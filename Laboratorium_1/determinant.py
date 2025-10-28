from copy import deepcopy

def transpoze(matrix):
    return Matrix([[matrix[j][i] for j in range(matrix.size()[0])] for i in range(matrix.size()[1])]) 

class Matrix:
    def __init__(self, arg, filler = 0):
        if type(arg) == tuple:
            row_dim, col_dim = arg
            self.__matrix = [[filler for i in range(col_dim)] for j in range(row_dim)]
        else:
            self.__matrix = deepcopy(arg)
            #self.__matrix = [[arg[i][j] for j in range(len(arg[0]))] for i in range(len(arg))]

    def size(self):
       return len(self.__matrix), len(self.__matrix[0])

    def __getitem__(self, index: int):
        return self.__matrix[index]

    def __add__(self, other):
        if other.size() != self.size():
            raise ValueError('Wrong dimensions!')

        row_dim, col_dim = self.size()
        matrix = [[other[i][j] + self[i][j] for j in range(col_dim)] for i in range(row_dim)]

        return Matrix(matrix)
    
    def __mul__(self, other):
        if self.size()[1] != other.size()[0]:
            raise ValueError('Invalid inner dimensions!')
        
        n, inner = self.size()
        inner, m = other.size()
        
        matrix = []
        for i in range(n):
            row = []
            for j in range(m):
                val = 0
                for k in range(inner):
                    val += self.__matrix[i][k] * other.__matrix[k][j]
                row.append(val)
            matrix.append(row)
        return Matrix(matrix)

    def __str__(self):
        result = ''
        for i in range(len(self.__matrix)):
            string = '|'
            for j in range(len(self.__matrix[0])):
                string += f'{self.__matrix[i][j]} '
            result += string[:-1] + '|\n'
        return result[:-1]
    
    def __setitem__(self, index: int, replacement): # Na potrzeby wyznacznika
        self.__matrix[index] = replacement

    def det(self, acc = 1) -> float:
        row_dim, col_dim = self.size()
        
        if row_dim != col_dim:
            raise ValueError('Matrix is not quadratic!')
        elif row_dim == 2:
            return acc * (self[0][0] * self[1][1] - self[0][1] * self[1][0])

        matrix_copy = deepcopy(self)

        if matrix_copy[0][0] == 0:
            for i in range(1, row_dim):
                if matrix_copy[i][0] != 0:
                    matrix_copy[0], matrix_copy[i] = matrix_copy[i], matrix_copy[0]
                    acc *= -1
                    break
            else:
                return 0   
              
        new_matrix = Matrix([[matrix_copy[0][0] * matrix_copy[i][j] - matrix_copy[i][0] * matrix_copy[0][j] for j in range(1, row_dim)]for i in range(1, row_dim)])
        a11 = matrix_copy[0][0]
        del(matrix_copy)

        return new_matrix.det(acc / a11 ** (row_dim - 2))


#Część testowa
m1 = Matrix([[1, 0, 2], [-1, 3, 1]])
m2 = Matrix((2, 3), 1)
m3 = Matrix([[3, 1], [2, 1], [1, 0]])

print(f'Wynik transpozycji macierzy m1:\n{Matrix(transpoze(m1))}')    
print(f'Wynik działania dodawania m1 i m2:\n{m1 + m2}')
print(f'Wynik mnożenia m1 i m3:\n{m1 * m3}')