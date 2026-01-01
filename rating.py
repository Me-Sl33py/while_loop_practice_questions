ratings = ['4+', '9+', '12+', '17+', '4+', '12+', '4+', '9+', '17+', '12+', '4+', '17+']
contain_rating = {}

# for loop#####
# for i in ratings:
#     if i in contain_rating:
#         contain_rating[i] = contain_rating.get(i,0)+1
#     else:
#         contain_rating[i]=1
# print(contain_rating)

i = 0
while i < len(ratings):
    if ratings[i] in contain_rating:
        contain_rating[i] = contain_rating.get(ratings[i],0)+1
    else:
        contain_rating[ratings[i]]=1
    i+=1
print(contain_rating)

# i=0
# while ratings:
#     rating = ratings.pop()
#     if rating in contain_rating:
#         contain_rating[rating]=contain_rating.get(rating,0)+1
#     else:
#         contain_rating[rating]=1
#         i+=1
# print(contain_rating)


