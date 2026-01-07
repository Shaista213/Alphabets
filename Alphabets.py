
                                                                      ###ALPHABETS###


#01. Pattern-             *             
#                       *   *           
#                     *       *         
#                   * * * * * * *       
#                 *               *     
#               *                   *   
#             *                       * 

'''
n = int(input('Enter any number(rows and columns):'))
for rows in range(1,n+1):
    for columns in range(1,2*n):
        if rows==(n+1)//2 and columns-rows>=0 and columns-rows<n:
            print('*', end=' ')
        elif rows+columns==(n+1) or columns-rows==n-1:
            print('*', end=' ')
        else:
            print(' ',end=' ')
    print()
'''

#02. Pattern-  * * * * * *   
#              *           * 
#              *           * 
#              * * * * * *   
#              *           * 
#              *           * 
#              * * * * * *  

'''
n = int(input('Enter any number(rows and columns):'))
for rows in range(1,n+1):
    for columns in range(1,n+1):
        if (rows==1 and columns==n) or rows==n and columns==n or (rows==(n+1)//2 and columns==n):
            print(' ', end=' ')
        elif rows==1 or rows==(n+1)//2 or rows==n or columns==1 or columns==n :
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print()
'''

#03. Pattern-   * * * * * * 
#             *             
#             *             
#             *             
#             *             
#             *             
#              * * * * * * 

'''
n = int(input('Enter any number(rows and columns):'))
for rows in range(1,n+1):
    for columns in range(1,n+1):
        if (rows==1 and columns==1) or (rows==n and columns==1):
            print(' ', end=' ')
        elif rows==1 or rows==n or columns==1:
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print()
'''

#04. Pattern- * * * * * *   
#             *           * 
#             *           * 
#             *           * 
#             *           * 
#             *           * 
#             * * * * * *   

'''
n = int(input('Enter any number(rows and columns):'))
for rows in range(1,n+1):
    for columns in range(1,n+1):
        if (rows==1 and columns==n) or (rows==n and columns==n):
            print(' ', end=' ')
        elif rows==1 or rows==n or columns==1 or columns==n:
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print()
'''

#05. Pattern- * * * * * * * 
#             *             
#             *             
#             * * * * * * * 
#             *             
#             *             
#             * * * * * * * 

'''    
n = int(input('Enter any number(rows and columns):'))
for rows in range(1,n+1):
    for columns in range(1,n+1):
        if rows==1 or rows==(n+1)//2 or rows==n or columns==1:
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print()
'''


#06. Pattern- * * * * * * * 
#             *             
#             *             
#             * * *         
#             *             
#             *             
#             *   

'''
n = int(input('Enter any number(rows and columns):'))
for rows in range(1,n+1):
    for columns in range(1,n+1):
        if rows==1 or (rows==(n+1)//2 and columns<(n+1)//2) or columns==1:
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print()
'''

#07. Pattern-   * * * * * * 
#             *             
#             *             
#             *     * * * * 
#             *     *     * 
#             *     *     * 
#               * *       *  

'''
n = int(input('Enter any number(rows and columns):'))
for rows in range(1,n+1):
    for columns in range(1,n+1):
        if (rows==1 and columns==1) or (rows==n and columns==1) or (rows==n and columns==(n+1)//2):
            print(' ', end=' ')
        elif rows==1 or columns==1 or (rows==n and columns<=(n+1)//2) or (rows==(n+1)//2 and columns>=(n+1)//2) or (columns==n and rows>=(n+1)//2) or (columns==(n+1)//2 and rows>=(n+1)//2):
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print()
'''

#08. Pattern- *           * 
#             *           * 
#             *           * 
#             * * * * * * * 
#             *           * 
#             *           * 
#             *           * 

'''
n = int(input('Enter any number(rows and columns):'))
for rows in range(1,n+1):
    for columns in range(1,n+1):
        if rows==(n+1)//2 or columns==1 or columns==n:
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print()
'''

#09. Pattern- * * * * * * * 
#                   *       
#                   *       
#                   *       
#                   *       
#                   *       
#             * * * * * * * 

'''
n = int(input('Enter any number(rows and columns):'))
for rows in range(1,n+1):
    for columns in range(1,n+1):
        if columns==(n+1)//2 or rows==1 or rows==n:
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print()
'''

#10. Pattern- * * * * * * * 
#                   *       
#                   *       
#                   *       
#             *     *       
#             *     *       
#             * * * * 

'''
n = int(input('Enter any number(rows and columns):'))
for rows in range(1,n+1):
    for columns in range(1,n+1):
        if rows==n-(n//2) and columns==1:
            print(' ',end=' ')
        elif columns==(n+1)//2 or rows==1 or (rows==n and columns<=(n+1)//2) or (columns==1 and rows>=(n+1)//2):
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print()
'''

#11. Pattern- *     *       
#             *   *         
#             * *           
#             *             
#             * *           
#             *   *         
#             *     *       

'''
n = int(input('Enter any number(rows and columns):'))
for rows in range(1,n+1):
    for columns in range(1,n+1):
        if columns==1 or rows+columns==(n//2)+2 or rows-columns==n//2:
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print()

'''

#12. Pattern- *             
#             *             
#             *             
#             *             
#             *             
#             *             
#             * * * * * * *

'''
n = int(input('Enter any number(rows and columns):'))
for rows in range(1,n+1):
    for columns in range(1,n+1):
        if columns==1 or rows==n:
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print()
'''

#13. Pattern- *           * 
#             * *       * * 
#             *   *   *   * 
#             *     *     * 
#             *           * 
#             *           * 
#             *           * 

'''
n = int(input('Enter any number(rows and columns):'))
for rows in range(1,n+1):
    for columns in range(1,n+1):
        if columns==1 or columns==n or (rows==columns and rows<=(n+1)//2) or (rows+columns==(n+1) and rows<=(n+1)//2):
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print()
'''

#14. Pattern- *           * 
#             * *         * 
#             *   *       * 
#             *     *     * 
#             *       *   * 
#             *         * * 
#             *           * 

'''
n = int(input('Enter any number(rows and columns):'))
for rows in range(1,n+1):
    for columns in range(1,n+1):
        if columns==1 or columns==n or rows==columns:
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print()
'''

#15. Pattern-   * * * * *   
#             *           * 
#             *           * 
#             *           * 
#             *           * 
#             *           * 
#               * * * * *  

'''
n = int(input('Enter any number(rows and columns):'))
for rows in range(1,n+1):
    for columns in range(1,n+1):
        if (rows==1 and columns==1) or (rows==n and columns==1) or (rows==1 and columns==n) or (rows==n and columns==n):
            print(' ', end=' ')
        elif rows==1 or rows==n or columns==1 or columns==n:
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print()
'''

#16. Pattern- * * * * * *   
#             *           * 
#             *           * 
#             * * * * * *   
#             *             
#             *             
#             *  

'''
n = int(input('Enter any number(rows and columns):'))
for rows in range(1,n+1):
    for columns in range(1,n+1):
        if (rows==1 and columns==n) or (rows==(n+1)//2 and columns==n):
            print(' ', end=' ')
        elif rows==1 or rows==(n+1)//2 or columns==1 or (columns==n and rows<=(n+1)//2):
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print()
'''

#17. Pattern-   * * *     
#             *       *   
#             *       *   
#             *     * *   
#              * * * *   
#                      * 

'''
n = int(input('Enter any number(rows and columns):'))
for rows in range(1,n+1):
    for columns in range(1,n+1):
        if (rows==2 and columns==2) or (rows==n-1 and columns==2) or (rows==2 and columns==n-1) or columns==1 or rows==1 or (rows==n-1 and columns==n) or (rows==n and columns==2) or (rows==n and columns==n-1) or (rows==2 and columns==n) or (rows==n-1 and columns==1):
            print(' ', end=' ') 
        elif rows==2 or rows==n-1 or columns==2 or columns==n-1 or (rows==n-2 and columns==n-2) or (rows==n and columns==n):
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print()
'''

#18. Pattern- * * * *  
#             *       *        
#             *       *        
#             *       *        
#             * * * *  
#             * *             
#             *   *     
#             *     *   
#             *       *

'''
n = int(input('Enter any number(rows and columns):'))
for rows in range(1,n+1):
    for columns in range(1,n+1):
        if (rows==1 and columns==(n+1)//2) or (rows==(n+1)//2 and columns==(n+1)//2):
            print(' ',end=' ')
        elif (rows==1 and columns<=(n+1)//2) or columns==1 or (rows==(n+1)//2 and columns<=(n+1)//2)  or (columns==(n+1)//2 and rows<=(n+1)//2) or rows-columns==n//2:
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print()
'''

#19. Pattern- * * * * * * * 
#             *             
#             *             
#             * * * * * * * 
#                         * 
#                         * 
#             * * * * * * *

'''
n = int(input('Enter any number(rows and columns):'))
for rows in range(1,n+1):
    for columns in range(1,n+1):
        if (columns==1 and rows<=(n+1)//2) or (columns==n and rows>=(n+1)//2) or rows==1 or rows==n or rows==(n+1)//2:
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print()
'''

#20. Pattern- * * * * * * * 
#                   *       
#                   *       
#                   *       
#                   *       
#                   *       
#                   * 

'''
n = int(input('Enter any number(rows and columns):'))
for rows in range(1,n+1):
    for columns in range(1,n+1):
        if columns==(n+1)//2 or rows==1:
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print()
'''

#21. Pattern- *           * 
#             *           * 
#             *           * 
#             *           * 
#             *           * 
#             *           * 
#             * * * * * * * 

'''
n = int(input('Enter any number(rows and columns):'))
for rows in range(1,n+1):
    for columns in range(1,n+1):
        if columns==1 or columns==n or rows==n:
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print()
'''


#22. Pattern- *                               * 
#               *                           *   
#                 *                       *     
#                   *                   *       
#                     *               *         
#                       *           *           
#                         *       *             
#                           *   *               
#                             *    

'''
n = int(input('Enter any number(rows and columns):'))
for rows in range(1,n+1):
    for columns in range(1,2*n):
        if rows==columns or rows+columns==2*n:
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print()
'''


#23. Pattern- *           * 
#             *           * 
#             *           * 
#             *     *     * 
#             *   *   *   * 
#             * *       * * 
#             *           * 

'''
n = int(input('Enter any number(rows and columns):'))
for rows in range(1,n+1):
    for columns in range(1,n+1):
        if columns==1 or columns==n or (rows==columns and rows>=(n+1)//2) or (rows+columns==n+1 and rows>=(n+1)//2):
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print()
'''

#24. Pattern- *           * 
#               *       *   
#                 *   *     
#                   *       
#                 *   *     
#               *       *   
#             *           *

'''
n = int(input('Enter any number(rows and columns):'))
for rows in range(1,n+1):
    for columns in range(1,n+1):
        if rows==columns or rows+columns==n+1:
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print()
'''

#25. Pattern- *           * 
#               *       *   
#                 *   *     
#                   *       
#                   *       
#                   *       
#                   * 

'''
n = int(input('Enter any number(rows and columns):'))
for rows in range(1,n+1):
    for columns in range(1,n+1):
        if (rows==columns and rows<=(n+1)//2) or (rows+columns==n+1 and rows<=(n+1)//2) or (columns==(n+1)//2 and rows>=(n+1)//2):
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print()
'''

#26. Pattern- * * * * * * * 
#                       *   
#                     *     
#                   *       
#                 *         
#               *           
#             * * * * * * * 

'''
n = int(input('Enter any number(rows and columns):'))
for rows in range(1,n+1):
    for columns in range(1,n+1):
        if rows==1 or rows+columns==n+1 or rows==n:
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print()
'''











    


