def sudoku_grid_correct(sudoku: list):
    def block_correct(sudoku: list, row_no: int, column_no: int):
  row_count = row_no
  a = []
  b =[]
  x = 0
  g = 0
  n = []
  count = 0
  while x != 3:
    for row in sudoku[row_count]:
      a.append(row)
    b.append(a[column_no:column_no + 3])
    row_count += 1
    x += 1
    a = []
  for item in b:
    for element in item:
      if element > 0:
        if element in n:
          return False
        n.append(element)

  return True

        
    
  
  
  #if g > 0:
   # return False
  #else:
   # return True
    
  

    
    
      
     






























if __name__ == "__main__":
  
