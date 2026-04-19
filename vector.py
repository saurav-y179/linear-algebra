import  math  
from typing import List, Union

Number = Union[int, float]


class  Vector:
    """Represent a mathematical vector stored as a list of numbers."""

    def __init__(self,values: List[Number]) -> None:
        """Initialize a vector from a non-empty list of values."""
        if not isinstance(values,list):
            raise TypeError("vectors  must be list")
        if len(values)== 0:
            raise ValueError("length of  values can't be  zero")
        self.values = values 
        self.n =  len(values)
    def check_dim(self,other: "Vector") -> None:
        """Validate that another operand is a vector of the same dimension."""
        if not isinstance(other,Vector):
            raise TypeError("operand must be  a  vector")
        if self.n != other.n:
            raise ValueError("vectors  must be of  equal dimension")
    def __repr__(self) -> str:
        """Return the string representation of the vector."""
        return f"vector:{self.values}"
    def add(self,other: "Vector") -> "Vector":
        """Return the vector sum of this vector and another vector."""
        self.check_dim(other)
        return Vector([a+b for a,b in zip(self.values,other.values)])
    def subtract(self,other: "Vector") -> "Vector":
        """Return the vector difference of this vector and another vector."""
        self.check_dim(other)
        return Vector([a-b for a,b in zip(self.values,other.values)])
    def dot_product(self,other: "Vector") -> Number:
        """Return the dot product of this vector and another vector."""
        self.check_dim(other)
        return sum([a*b for a,b in zip(self.values,other.values)])
    def scale(self,scalar: Number) -> "Vector":
        """Return a new vector scaled by the given scalar."""
        return Vector([scalar*i for i in self.values])
    def magnitude(self) -> float:
        """Return the Euclidean magnitude of the vector."""
        return math.sqrt(self.dot_product(self))
    def angle(self,other: "Vector") -> float:
        """Return the angle in degrees between this vector and another vector."""
        self.check_dim(other)
        mag1 = self.magnitude()
        mag2 = other.magnitude()
        if mag1 ==0 or  mag2 ==0 :
            raise ValueError("can't compute angle  with a zero  vector  ")
            
        k =  self.dot_product(other)/(mag1*mag2) 
        k = max(-1,min(1,k))
        ang = math.acos(k)
        return math.degrees(ang)
