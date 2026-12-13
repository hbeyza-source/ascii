# An ASCII art company is trying to compute some statistics on theirs pictures. For doing so, the company is needing a Python program able to compute the statistics in the use of the different characters on their pictures.

You are asked to write a Python program that opens a text file named landscape.txt, that contains a picture converted in ASCII characters. The size of the picture is not known a priori.

Then, the program asks the user where to compute the statistics, for doing so, the program must ask for the position of a square in the picture. The square position is given by asking a coordinate (X,Y) and the square size N, the coordinate indicates the upper left corner of the square. Assuming that in the original image, the upper left corner has the coordinate (0,0), the program must check if the provided square is placed inside the picture or not. In the negative case, the program terminates showing the user an error.

Once a useful square is read, the program must count in the mentioned area the occurrences of each character and provide this information as a percentage.

The program must be structured using functions, and errors regarding the file manipulation must be handled.
