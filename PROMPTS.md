# Prompts used
Tool: Claude Code, with its "ponytail" (minimal code) plugin. Only the prompts for fixing the repo and building the backend and frontend. In order, as typed; long pastes are labelled, repeats removed. Screenshots were attached to a few.

```text
three tests are failing in test_feed.py, fix feed.py but dont touch the tests. city names like "Bangalore" are not becoming Bengaluru so lowercase it before checking. "0-2 yrs" is taken as 2, it should take the smallest number. same job in different case is showing twice, so ignore case while removing duplicates.

then add the search function with city and role filter, newest first, and make GET /jobs?city=Pune&q=analyst for it. add tests for when it works and when it fails also.

use ponytail skills to avoid writing abundant verbose code.
```
```text
- Frontend: build one mobile-first page that shows the fresher feed with a city filter and a search box, and deploy it (Vercel, Netlify, GitHub Pages...).
use all frontend skills and make a html with tailwind css file and make a world class polished like airbnb level, apple levle polished with minimal code, use responsiveness skills
```
```text
deploy in cloudflare then, will it work? use it's cli to deploy?
```
```text
add icons of each city, in cards and filter use libraries
```
```text
cities relatable icons or use svg to represent these indian cities like travelling cities, and there is no theme switcher here add that too
```
```text
is there any autocomplete or suggestion thing we can add in frontend while typing the role.
```
```text
in search bar few things in placeholder which will appear one at a time with a transitioon like the last one will go up and new one will appear from below.
and in mobile when i write something in search bar show the first thing while scrolling the section automatically to the top suggestion
```
```text
[pasted: an AI answer suggesting <datalist> autocomplete]
do this also
```
```text
the scrolling effect should be very smooth
```
```text
the selected text color is not readable
```
```text
suggestions ?
```
```text
is this suggestion? i want the search box to expand and then show the suggestions
```

## Written after the task, not used to build it
```text
three tests are failing in test_feed.py, fix feed.py but dont touch the tests. city names like "Bangalore" are not becoming Bengaluru so lowercase it before checking. "0-2 yrs" is taken as 2, it should take the smallest number. same job in different case is showing twice, so ignore case while removing duplicates.

then add the search function with city and role filter, newest first, and make GET /jobs?city=Pune&q=analyst for it. add tests for when it works and when it fails also.
```
