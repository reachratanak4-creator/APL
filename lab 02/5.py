score = 75
passing_score =50
maxinum_score=100

is_passed = score >= passing_score
is_perfect = score ==maxinum_score
is_failed = score < passing_score

print("Student score: ", score)
print("passed: ", is_passed)
print("Perfect score: ", is_perfect)
print("failed: ", is_failed)