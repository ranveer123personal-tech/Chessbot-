
chessboard=[[4,2,3,9,5,3,2,4],#0
            [1,1,1,1,1,1,1,1],#1
            [0,0,0,0,0,0,0,0],#2
            [0,0,0,0,0,0,0,0],#3
            [0,0,0,0,0,0,0,0],#4
            [0,0,0,0,0,0,0,0],#5
            [-1,-1,-1,-1,-1,-1,-1,-1],#6
            [-4,-2,-3,-5,-9,-3,-2,-4]] # 7 and -ve to differentiate me with my opponent.
            #0,1,2,3,4,5,6,7
def Chesspiece_movement(lst,i,j):
    ask_atk_or_move = int(input("enter 1 for attack and 0 for move"))
    if ask_atk_or_move > 0:
        new_i, new_j = map(int, input("enter new i and j separated by a space: ").split())
        if lst[new_i][new_j] > 0:  # means it is own piece t is fundamentally incorrect.
            print('impossible cannot do by game rules')
        else:
            lst[new_i][new_j] = lst[i][j]
            lst[i][j] = 0
            print(lst)
    else:
        new_i, new_j = map(int, input("enter new i and j separated by a space: ").split())
        lst[new_i][new_j] = lst[i][j]
        lst[i][j] = 0
        print(lst)

def Advanced_Movement_generator(i,j):
    """after much thinking and test on functions and logics you can see above now it is time to write. Good also queen is just Rook+Bishop."""
    lst=[]
    # Damn
    # also some opponent pieces values are -ve values think of that also.
    x = int(input("Enter the chess piece value pawn = 1 , king= 9, knight = 2,'Bishop'-3 , 'Rook' -4, queen=5  "))
    if x == 1:
        # pawn
        pawn = [[(i + 1, j + 1)], [(i + 1,j - 1)], [(i, j)]]
        lst.extend(pawn)
    if x == 9:
        # king
        king=[[i+1,j],[i-1,j],[i+1,j+1],[i+1,j-1],[i-1,j+1],[i-1,j-1],[i,j+1],[i,j-1]]
        lst.extend(king)
    if x ==2:
        # Knight the direction list is up then right then down then left
        lst.extend([[i+2,j+1],[i+2,j-1],[i+1,j+2],[i-1,j+2],[i-2,j+1],[i-2,j-1],[i+1,j-2],[i-1,j-2]])
    if x == 3: # bishop
        lst.extend([],[],[],[])
        for n in range(1,max((8-i),(8-j),i,j)): # you know what this 1 stops the original piece movement like put where it is so i skipped it in future if it needs that movement remove 1 form here.
            lst[0].append((i+n,j+n))
            lst[1].append((i-n,j-n))
            lst[2].append((i-n,j+n))
            lst[3].append((i+n,j-n))


    if x == 4:# Rook
        lst.extend([], [], [], [])
        for n in range(1,max(i,j,(8-i),(8-j))):
            lst[0].append((i+n,j))
            lst[1].append((i,j+n))
            lst[2].append((i-n,j))
            lst[3].append((i,j-n))

    if x == 5: # queen
        lst.extend([],[],[],[],[],[],[],[])
        for n in range(1,max(i,j,(8-i),(8-j))):
            lst[0].append((i + n, j + n))
            lst[1].append((i - n, j - n))
            lst[2].append((i - n, j + n))
            lst[3].append((i + n, j - n))
            lst[4].append((i+n,j))
            lst[5].append((i,j+n))
            lst[6].append((i-n,j))
            lst[7].append((i,j-n))
    final_list=[]
    # Now add a filter for the updated code the one downside on 29-9-2026 is old now after that update and in future if i forgot to delete it and if i see it and thought i added it then use your brain and see if the code needs rebuilding if still you fuck up then you deserve it. 
    for k in lst:
        if 0<=min(k)<8 and 0<=max(k)<8:
            final_list.append(k)
        else:# here else means don't break the loop go here
            final_list.append(None)
            continue # means skip this iteration and go to next i
    print("list of all legal and Ilegeal moves",lst)
    # if x in [1,9,2]:
    #
    #     for w,l in enumerate(final_list):
    #
    #         if l is not None:
    #             Piece_in_Box=chessboard[l[0]][l[1]]
    #             if Piece_in_Box<1:
    #                 continue
    #             elif 0<Piece_in_Box:
    #                 final_list[w]=None
    #             else:
    #                 print("something really broke in Advanced Movement")
    #         else:
    #             continue
    # if x in [3,4,5]:
    #     n=0
    #     for i in range(n,len(final_list)-(4-n),3):
    #         Coordinate=final_list[i]
    #         if Coordinate is not None:
    #             Piece_in_Box = chessboard[Coordinate[0]][Coordinate[1]]
    #             if Piece_in_Box < 1:
    #                 continue
    #             else:  # now here add a loop which goes foreward just like that and make all else movement into none cause i think you hit into none and after that you cant go to those coordinates even if you want to cause there shall be continous movement it cant jump.
    #                 for k in range(i,len(final_list)-(4-n),3):
    #                     final_list[k]=None
    #         else:
    #             continue
    #         n=n+1
    #         if n>4:
    #             break

    return final_list
a=Advanced_Movement_generator(1,1)
print(a)



