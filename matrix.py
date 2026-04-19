from typing import List

from  vector import Vector


class  Matrix:
    """Represent a matrix as a list of row vectors."""

    def __init__(self,rows: List[Vector]) -> None:
        """Initialize a matrix from a non-empty list of equally sized row vectors."""
        if not isinstance(rows,list):
            raise   TypeError("rows  must be list  ")
        if  len(rows) == 0:
            raise ValueError("operand can't be zero vector ")
        for row in rows:
            if not isinstance(row,Vector):
                raise TypeError("each row must be  a  Vector .")
        for  row in rows:
            if row.n != rows[0].n:
                raise ValueError("rows  must be  same  dimension")
        self.rows  = rows
        self.num_rows =  len(rows)
        self.num_columns =  rows[0].n
    def __repr__(self) -> str:
        """Return the string representation of the matrix."""
        return f"Matrix{self.rows}"
    def check_dim(self,other: "Matrix") -> None:
        """Validate that another matrix has the same shape."""
        if not isinstance(other,Matrix):
            raise TypeError("operand must be  a Matrix")
        if self.num_columns != other.num_columns or  self.num_rows != other.num_rows:
            raise ValueError("both matrices must have same shape .")
    def add(self,other: "Matrix") -> "Matrix":
        """Return the matrix sum of this matrix and another matrix."""
        self.check_dim(other)
        new_rows = []
        for i in range(self.num_rows):
             new_rows.append(self.rows[i].add(other.rows[i]))            
        return Matrix(new_rows)
    def subtract(self,other: "Matrix") -> "Matrix":
        """Return the matrix difference of this matrix and another matrix."""
        self.check_dim(other)
        new_rows  = []
        for i in range(self.num_rows):
            new_rows.append(self.rows[i].subtract(other.rows[i]))
        return Matrix(new_rows)
    def transpose(self) -> "Matrix":
        """Return the transpose of the matrix."""
        new_rows = []
        for i in range((self.num_columns)):
            new_row = []
            for  j in range((self.num_rows)):
                new_row.append(self.rows[j].values[i])
            new_rows.append(Vector(new_row))
        return Matrix(new_rows)
    def multiply(self,other: "Matrix") -> "Matrix":
        """Return the matrix product of this matrix and another matrix."""
        new_rows = []
        if self.num_columns !=other.num_rows:
            raise ValueError("matrices must be in m*n and n*p form")
        other_T =  other.transpose()
        for i in range(self.num_rows):
            new_row = []
            for j in range(other_T.num_rows):
               new_row.append(self.rows[i].dot_product(other_T.rows[j]))
            new_rows.append(Vector(new_row))
        return Matrix(new_rows)
