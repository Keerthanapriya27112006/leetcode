
class Solution:
    def flipAndInvertImage(self, image):
        result = []

        for row in image:
            new_row = row[::-1]

            for i in range(len(new_row)):
                new_row[i] = 1 - new_row[i]

            result.append(new_row)

        return result
