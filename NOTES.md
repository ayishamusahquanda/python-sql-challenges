## Leap Year

**What was hard**: remembering and understanding century-year rules for 1900.
**What I tried first**: year % 4 == 0 which did not work for 1900 and 2100.
**What worked**: dividing by 400, 100, then 4.

## Most Common Year

**What was hard**: handling punctuations without fusing words ("end.start")
**What I tried**: sentence.replace(",", "") —— missed other punctuations and words were fused together
**What worked**: re.sub(r"\[^\\w\\s]", " ", ...) then .split(), plus an explicit loop over words for correct tie-breaking.
**Decision**: first words to appear wins; empty or no string return 'None'

## Palindrome

**What was hard**: making sure punctuation between letters ("canal:" -> "canal", not fused or split weirdly) did not distort the string
**What I tried**: phrase.replace(" ", "").lower() —— missed punctuation ("Panama" trailing colon left in) and did not handle other whitespace
**What worked**: for ch in phrase.lower(): if ch.isalnum(): cleaned = cleaned + ch, then cleaned ==cleaned\[::-1]; which was easier for me to understand what the code is doing.
**Decision**: empty / punctuation-only -> True; digits count as characters; non-string -> TypeError

## Second Largest
**What was hard**: the "demote old maximum" case——[10, 8, 12] must give 10 and not 8. Also uniqueness—[5, 5, 3] must give 3 and not 5.
**What I tried**: a two-pass idea (find largest, then largest < largest) but that needed max(), which is forbidden. Also, I tried removing duplicates but it needed set(), but the constraints pushed me to a single pass without helper functions.
**What worked**: one pass with largest/second trackers, None to "unset" sentinel, explicit guard so an old maximum only demotes to second when it beats the current second, and v == largest duplicates ignored.
**Decision**: None for anything fewer than two unique values.

## Transfer Fee Calculator
**What was hard**: Using math.isinstance before knowing what it does and the isntace where amount is an integer, boolean or float.
**What I tried**: I defined the function first with the amount and fee for amount <= 100 and amount <= 500
**What worked**: Typing the instance and error definitions before the fee to get from a specific amount.

## Two Numbers That Add Up
**What was hard**: Understanding why I needed to import time.
Seeing why the second solution is faster. Searching a list for a partner means walking it again every time, while a dictionary finds it straight away.
The order of steps in the fast version: it has to check complement in seen before adding the current number, or a number can pair with itself.
Waiting for the 100,000 run. It looked frozen for over three minutes, but it was just doing about 5 billion checks.
**What I tried**: I compared every pair of numbers.
**What worked**: Testing both versions on edge cases first: duplicates, negative numbers, no answer, an empty list and a single number.
Comparing the answers by checking that the two numbers add up, since both versions can return different valid pairs.
Timing at growing sizes before the 100,000 run, which let me predict about 190 s. The real run took 198 s.
A worst-case list where the only matching pair is at the very end, so both versions had to do their maximum work.

## Compress And Restore
**What was hard**: Counts with more than one digit. My decoder first needs to read several digits, because 12 a's is encoded as a12.
Remembering to save the last group after the loop ends, since the loop only saves a group when the character changes.
Seeing that digit inputs break the format, because the encoded text can't tell a character from a count.
**What worked**: Testing with digit inputs and a bulk test over every short string, which gave a number (about 93% broken) instead of a guess.
Adding a ; after each count in an optional safe version, which fixed every case I tried.
**Answer to the brief**: No. Decoding gives back the original only when the input contains no digits. With digits, the encoded text is ambiguous, because "a111" could mean "a once, then 1 once" or "a, 111 times". The only digit input that survived was a lone '1', and only by luck.

## Clean The Phone Numbers
**What was hard**: The numbers look very different but follow only a few layouts. Stripping everything except the digits first is what makes them comparable.
Telling 233241234567 (country code) apart from a 9-digit number that starts with 233, which is why length is checked in the branches.
Writing reasons that match the real problem. My first idea would have called +44... "too long", which is true but unhelpful.
**What worked**: Splitting the work into check_phone (returns number or reason) and clean_phone (returns number or None), so the rejected list comes from the same logic as the cleaning.
Testing the five numbers from the brief first, then extra messy cases (brackets, 00233, letters, empty, None).
**Limits**: Network prefixes aren't validated, and I assumed 9 digits after the leading 0.

## Account Balance Tracker
**What was hard**: Deciding what to do with an unknown type, since the brief doesn't give the answer. I chose to stop with a clear error and explained why.
Deciding what "first" means when the list might be out of order. I sorted by date and kept same-day order.
Floating-point money errors, which is why I used Decimal.
**What worked**: Checking all rows before calculating anything.
Testing a case with a balance of exactly zero, an unknown type, a negative amount, an unsorted list and an empty list.
**Limits**: Dates must be in YYYY-MM-DD form.
Bad rows stop the whole calculation instead of being skipped.

## Merge Two Sorted Lists
**What was hard**: Remembering what happens when one list runs out before the other, which is the job of the two extend lines.
Making sure the empty-list cases work without special code.
**What worked**: Using one pointer per list instead of removing items from the front (which would change the inputs).
Testing the edge cases by hand, then 1,000 random cases against Python's built-in sorting.
**Limits*: The inputs must already be sorted. If they aren't, the output won't be sorted either, and the function doesn't check.
It does about as many steps as there are items in both lists combined, which is the best you can do since every item must be looked at.

## Two Numbers That Add Up
**Approach**: I used two solutions: one that checks every pair (slow), and one that walks the list once with a dictionary (fast).
I ran both against a set of tests (duplicates, negatives, no answer, empty list, single number) and they passed.
**What was hard**: Understanding why the dictionary version is faster, and why it has to check complement in seen before adding the current number.
Waiting about 3 minutes for the 100,000-number run of the slow version.
**What worked**: Timing at growing sizes (1,000 up to 16,000) before the big run. Each doubling made the slow version about 4 times slower.
On 100,000 numbers: slow version 197.99 s, fast version 0.00963 s, about 20,565 times quicker, with both returning (99998, 99999).


## Mini Inventory
**What was hard**: Learning that raise and try/except work as a pair: sell raises the error, and the calling code catches it.
Spotting a bug that doesn't crash. 
A negative order was accepted as a sale and increased the stock.
Order of checks. 
I first put the quantity check after stock[product] -= quantity, so the "Sale failed" message appeared but the stock had already changed (that's how I ended up with apple: 8).
**What I tried**: I wrote sell to compare quantity > product, which compares a number to a word instead of to the stock level.
I called sell("banana", 5) directly with no try/except, so the first error would have stopped the whole program.
I only made one custom error, with a vague "Not enough stock" message, and nothing for unknown products.
**What worked**: Validating first: quantity, then unknown product, then enough stock, and only then changing the dictionary.
Two custom errors (OutOfStockError, UnknownProductError) plus the built-in ValueError, with messages that say which product and how many are left.
Testing with a list of orders that included every failure case, and comparing the final stock to a number I worked out by hand (3 + 4 - 2 = 5).







## Newest Sign Ups
**What I tried**: Using double quotes instead of single quotes.
