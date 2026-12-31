"""The words of the book, page by page.

Each page is (id, class, html). `@id@` in the text becomes the number of that page. The runes and what they say come from
draw.py, and the asserts stop the book if a sentence no longer fits them. Where the facts come from is on the last page
but one, and in TO-CHECK.md.
"""
import datetime as dt

from draw import COUNT, DATA, FIRST, entry, grain, hand, low, painting, places, rune, sheet, spelt

says = lambda row, name, k: rune(row, name)["says"][k]
HAND = ("SAXON", ["Aesc", "Os", "Ger"])

# what the words below say
assert COUNT == {"ELDER": 24, "YOUNGER": 16, "SAXON": 29}
assert [n * (n - 1) * (n - 2) for n in COUNT.values()] == [12144, 3360, 21924] and 12144 + 3360 + 21924 == 37428
assert f"{dt.date(2026, 12, 27):%A}" == "Sunday" and f"{dt.date(2026, 12, 31):%A}" == "Thursday"
assert says("SAXON", "Aesc", 0) == "Tall, stubborn, and still standing."
assert says("SAXON", "Os", 1) == "Your mouth arrived before you did."
assert says("SAXON", "Ger", 2) == "Ask everybody to supper."
assert says("ELDER", "Pertho", 0) == "Nobody knows what it means. Really."
assert says("ELDER", "Jera", 1) == "You cannot hurry a turnip."
assert says("YOUNGER", "Naud", 2) == "Borrow a coat."
assert sum(1 for r in DATA["runes"] if r.get("misused")) == 12

empty = lambda rows, cols: "".join("<tr>" + "<td></td>" * cols + "</tr>" for _ in range(rows))
three = lambda row, first: "".join(entry(row, k) for k in range(first, min(first + 3, COUNT[row])))


def same():
    """The same letter in each of the three rows"""
    out = ""
    for e, y, s in (("Fehu", "Fe", "Feoh"), ("Uruz", "Ur", "Ur"), ("Thurisaz", "Thurs", "Thorn"), ("Ansuz", "Oss", "Os"), ("Kauna", "Kaun", "Cen"), ("Jera", "Ar", "Ger"), ("Pertho", None, "Peorth"), ("Algiz", None, "Eolhx"), ("Tiwaz", "Tyr", "Tir"), ("Laguz", "Logr", "Lagu")):
        out += "<tr>" + "".join(f"<td><b>{n}</b><br>{rune(row, n)['means']}</td>" if n else "<td>gone</td>" for row, n in (("ELDER", e), ("YOUNGER", y), ("SAXON", s))) + "</tr>"
    return f'<table class="plain three"><tr><th>Elder</th><th>Younger</th><th>Anglo-Saxon</th></tr>{out}</table>'


def finder():
    """Every name, and the page it is on"""
    out = ""
    for row, title in (("ELDER", "Elder"), ("YOUNGER", "Younger"), ("SAXON", "Anglo-Saxon")):
        names = sorted((r["name"], k) for k, r in enumerate(DATA["runes"][FIRST[row]:FIRST[row] + COUNT[row]]))
        out += f"<div><h3>{title}</h3>" + "".join(f'<div><b>{n}</b> <span>{low(DATA["runes"][FIRST[row] + k]["means"])}</span><i>@{"wolf" if (row, k) == ("YOUNGER", 15) else f"{row.lower()}{k // 3 + 1}"}@</i></div>' for n, k in names) + "</div>"
    return f'<div class="finder">{out}</div>'


def book():
    return [
        ("cover", "cover", ""),
        ("mine", "mine", '<div><h2>This book belongs to</h2><p class="line"></p><h2>and the squirrel</h2><p class="line"></p><p>Flick the pages, and it goes up the tree.<br>Flick them backwards, and it comes down again with the answer.</p></div>'),
        ("contents", "contents", "<h2>What is in it</h2>@CONTENTS@"),
        ("start", "", """<h2>Two minutes</h2><p>You have a bag, and in the bag there are some stones. Each stone has a <b>rune</b> on it, which is a letter out of a very old alphabet. You think of something that is on your mind, you shake the bag, and you take out three.</p>
<table class="plain"><tr><th>The first</th><td>is how it is.</td></tr><tr><th>The second</th><td>is the snag.</td></tr><tr><th>The third</th><td>is something to try.</td></tr></table>
<p>Every rune has a name, and the name is an ordinary word, such as <i>ice</i>, or <i>horse</i>, or <i>somebody else’s cattle</i>. You look at the three words, and you look at your own trouble, and you see if they have anything to say to each other. They generally do. You are good at that sort of thing. Everybody is.</p>
<p>That is all of it. You could begin now, with page @sock@ and a biro.</p>
<h3>The rest of the book</h3><p>Part one is how to make a bag, and how to read what comes out. Part two is all the runes, 69 of them, from three different alphabets. Part three is a story about some stairs. Part four is what people really did with runes, which was mostly to write their names on things. Part five is about how a set of letters came to be sold for telling fortunes, and it has a good bit and a bad bit.</p>
<p>And there is a squirrel. It has been in charge of messages for about eight hundred years, and we will come to it.</p>"""),
        ("not", "", """<h2>What it will not do</h2><p>It will not tell you what is going to happen. There is no scientific evidence that stones in a sock know anything about you. They are stones. They come out in the order that your hand meets them.</p>
<p>So this is for fun, and there are things that you must not use it for.</p>
<ul><li><b>Do not</b> use it for your health. If something hurts, or you have been low for a long time, see a doctor.</li><li><b>Do not</b> use it for money, or for the law, or to decide if you should sign something.</li><li><b>Do not</b> use it to find out what somebody else is thinking. Page @tale2@ has a quicker way.</li><li><b>Do not</b> let it frighten you, or anybody else. There is no bad rune. There are some with bad weather in them.</li></ul>
<h3>What it is good for</h3><p>It gets you to look at a thing from a side that you would not have picked. If you have been going round and round about your sister, and a stone says <i>beaver</i>, then you do at least have to stop.</p>
<h3>And it is a way in</h3><p>These are real letters. Real people cut them into combs and bones and bits of stick, and what they wrote was funny, and cross, and in love. By the end of this book you will be able to look at a runestone in a museum, and find a letter that you know.</p>"""),
        ("which", "", """<h2>Which bag?</h2><p class="part">Part one: the bag</p><p>There was never just one row of runes. People used them for more than a thousand years, all over the north of Europe, and the letters changed as the languages did. This book has three rows. Pick <b>one</b>, and do not mix them. They were hardly ever in the same room.</p>
<table class="plain"><tr><th>The Elder</th><td>24 runes. The oldest, from before the Vikings. Most of the bags in shops have this one. Nobody wrote down what the names meant, so they are clever guesses, worked out backwards.</td></tr><tr><th>The Younger</th><td>16 runes. This is the one that the Vikings had. It is quick to make. There are two old poems about it, with a verse for each rune, and they are gloomy and good.</td></tr><tr><th>The Anglo-Saxon</th><td>29 runes. This is the one from England. There is a long poem about it, and it is kinder than the other two. It has a beaver, if it is a beaver.</td></tr></table>
<h3>If you cannot decide</h3><p>Take the Younger. You can make sixteen in an afternoon, and there will still be some afternoon.</p>
<h3>What they are called</h3><p>A row of runes is a <b>futhark</b>. It is only the first six letters, F, U, TH, A, R and K, in the way that <i>alphabet</i> is alpha and beta. In England the sounds had moved by then, and so theirs is a <b>futhorc</b>.</p>"""),
        ("sock", "", """<h2>Make a bag</h2><p>You need one for every rune in the row, and they should all feel the same. If one of them has a corner, your fingers will learn it in a week, and then you will always get ice.</p>
<ul class="steps"><li><b>Pebbles.</b> Flat ones, as big as a large coin. Wash them, dry them for a day, and write on them with a paint pen. Take them from a garden centre or your own path. On a lot of beaches you are not allowed to.</li><li><b>Wood.</b> Saw a straight dry stick into slices, or cut up lolly sticks. This is the nearest to the old way. Rub the edges, and use a pencil first.</li><li><b>Clay.</b> The sort that dries by itself. Roll little balls, squash them, and press the runes in with a matchstick. If a child is helping, use this one.</li><li><b>Card.</b> Cut up a cereal box. It takes ten minutes, and it works just as well. The stones do not know that they are not stones.</li></ul>
<h3>Then the bag</h3><p>A sock. It has to be deep enough for your whole hand, and you must not be able to see in. If you want to sew something with a string at the top, that is lovely, and we will wait.</p>
<h3>No spare one</h3><p>Some bags in shops have a <b>blank</b> stone as well. It is not a rune. Page @shop@ is about where it came from. If your set has one, keep it. You will lose one of the others under the sofa, and then you can write on it.</p>
<h3>Say which way is up</h3><p>Put a small dot at the foot of each. Some of them look like another one when they are upside down.</p>"""),
        ("cut", "", f"""<h2>Up and down, and slanting</h2><p>Look along any of the rows on the next three pages. There are uprights, and there are slanting lines. There is nothing round, and there is hardly anything that is level. Why not?</p>
<p>Get a stick, and a knife that you are allowed to have, and you will see. Wood has a <b>grain</b>. It runs along the stick.</p>{grain()}
<p>A cut that goes across the grain stays open, and it shows. A cut that goes along the grain closes up, or it splits, or it just looks like more wood. So if you want a line to be seen, you slant it. And curves are horrible to cut, whichever way you go.</p>
<p>That is the usual explanation, and it is a good one. We do not have the first sticks, as wood rots. What we do have is metal, bone and stone, with letters on them that look as if they had been thought of by somebody with a stick.</p>
<h3>So do them in this order</h3><ol><li>The upright first, from top to bottom. If there are two, do both.</li><li>Then the slanting ones, from the upright outwards.</li><li>Do not tidy it up. If one arm is longer than the other, you are in very good company.</li></ol>
<p>They did not all agree about the shapes, either. The same rune can be tall or squashed, or face the other way. The ones in this book are the common ones, made plain enough for a pebble.</p>"""),
        ("copy1", "", f"""<h2>The Elder row, to copy</h2><p>24, in the order that is on a gold pendant from Vadstena in Sweden, made in about the year 500.</p>{sheet("ELDER", 12.6)}"""),
        ("copy2", "", f"""<h2>The Younger row, to copy</h2><p>16. These are the shapes called <i>long-branch</i>. There was a quicker way of doing them as well, with some of the branches left off, for people who were in a hurry.</p>{sheet("YOUNGER", 13.4)}"""),
        ("copy3", "", f"""<h2>The Anglo-Saxon row, to copy</h2><p>29, which is all the ones in the old poem. Some people in England had a few more.</p>{sheet("SAXON", 12.2)}"""),
        ("ask", "", """<h2>What to ask</h2><p>The stones do not say yes or no. If you ask them <i>will it rain</i>, and you get <i>horse</i>, you have nobody to blame but yourself. Ask something that has room in it.</p>
<table class="plain"><tr><th>Try</th><td>What is going on with me and my brother?</td></tr><tr><th></th><td>How do I get started on the garage?</td></tr><tr><th></th><td>What am I not seeing about this job?</td></tr><tr><th></th><td>What would make Thursday better?</td></tr><tr><th>Leave out</th><td>Will he ring? <i>You have a telephone too.</i></td></tr><tr><th></th><td>What are the numbers for Saturday? <i>If we knew, we would be on a boat.</i></td></tr><tr><th></th><td>Is it serious? <i>Ask a doctor.</i></td></tr></table>
<h3>Make it yours</h3><p>Ask about you, or about you and somebody. <i>Why is she like that</i> is a question for her. <i>What do I do when she is like that</i> is one for the sock.</p>
<h3>Say it out loud</h3><p>It is surprising how often that is the end of it. You hear yourself say it, and you know. If so, put the sock back in the drawer, and go and do whatever it was. It still counts as a reading. It was a very quick one.</p>
<h3>Write it down</h3><p>Do it <i>before</i> you draw. Questions change shape when they see an answer coming. There are pages for it at the back.</p>"""),
        ("shake", "", f"""<h2>Shake, and take three</h2><ol><li>Hold the bag in one hand, by the neck. Say your question.</li><li>Shake it. Go on until you have stopped thinking about how silly you look.</li><li>Put your other hand in, and <b>do not look</b>. Stir them about. Take the one that you come to, and not the one that feels right. They all feel right.</li><li>Put it down in front of you, on the left. Then do it again, twice.</li></ol>{places()}
<h3>One at a time</h3><p>Look at each stone before you take the next one. It is better like that, in the way that a joke is better if you do not get all of it at once. It is how they did it in the oldest account there is, on page @lots@.</p>
<h3>If one jumps out</h3><p>Then it was the squirrel. Put it back.</p>
<h3>Upside down</h3><p>Turn it the right way up. Some books have a second meaning for a rune that lands on its head. We leave that out. Eight of the Elder ones look the same both ways, so they could never have a bad day.</p>
<h3>No second go</h3><p>You may not put them back because you did not like them. If you did not like them, they are probably the interesting ones.</p>"""),
        ("three", "", """<h2>Three places</h2><h3>How it is</h3><p>The first stone is about now. It does not have an opinion. It is only a word for the sort of thing that you are in. Say it as if you were telling a friend about the weather. <i>It is ice, at the moment.</i> Then see if you want to argue.</p>
<h3>The snag</h3><p>The second stone is what is in the way. Be careful with this one, because you will want it to be somebody else. Try it on yourself first, like a hat. If it does not fit you, <i>then</i> you may pass it round.</p>
<p>A nice rune can be a snag. <i>Joy</i> in the second place is somebody who will not hear a word against the plan. <i>A gift</i> is one that has a string on it.</p>
<h3>Something to try</h3><p>The last stone is a thing to do. It should be small, and you should be able to do it this week. If it says <i>ride</i>, that is get up and go round there. It is not sell the house.</p>
<p>And a nasty one can be useful here. <i>Hail</i> to try means get indoors until it stops. <i>A thorn</i> means be a bit prickly, for once. <i>Need</i> means ask for help, and most of us would sooner lie down in the hail.</p>
<h3>Where these came from</h3><p>We made them up, for the machine on page @machine@. In the shops you will find past, present and future, which is what everybody does with three of anything. We thought that you had probably got the past already, and that nobody has got the future. So there is a snag.</p>"""),
        ("read", "", """<h2>How to read a rune</h2><p>In part two there is a piece for each of them. Here is how they go.</p>
<table class="plain"><tr><th>The top line</th><td>Its name, the sound that it stood for, its place in the row, and what the name means. If there is a question mark, then the people who study it are not sure either.</td></tr><tr><th>First</th><td>What we know about the name, or what the old verse says.</td></tr><tr><th>Then</th><td>What you might do with it. This is ours. No Viking ever said it.</td></tr><tr><th>The box</th><td>Three short ones, for the three places. Use those until you have some of your own.</td></tr></table>
<h3>But start with the word</h3><p>Before you read any of that, take the bare word. <i>Lake. Birch. Mouth.</i> Think about a real one. What does it do? What would you do, if you met one on the way to work? You know a great deal about birch trees and mouths, and it is better than anything in a book, as it is your own.</p>
<h3>Then hold it up to your question</h3><p>You asked about the garage, and it says <i>oak</i>. Well, they are big, and they take a hundred years. Do you want to finish the garage, or do you only want to begin it?</p>
<p>That was not in the oak. That was you. The oak got you to say it.</p>
<h3>It does not have to fit</h3><p>If nothing comes, say so, and go on to the next. One stone in three is usually just a stone.</p>"""),
        ("join", "", """<h2>Join them up</h2><p>Now you have three words. Make them into <b>one sentence</b>, and say it to somebody, or to the cat.</p>
<p>It goes like this: <i>It is</i> the first one, <i>but</i> the second one, <i>so</i> the third one.</p>
<table class="plain"><tr><th>Ice, need, horse</th><td>It is stuck, <b>but</b> I will not admit that I need anything, <b>so</b> I had better ask for a lift.</td></tr><tr><th>Gift, hail, day</th><td>They meant it kindly, <b>but</b> it all came down at once, <b>so</b> leave it until the morning.</td></tr><tr><th>Harvest, thorn, joy</th><td>It has gone really well, <b>but</b> I keep picking at one thing, <b>so</b> stop that, and have the party.</td></tr></table>
<p>The little words do the work. It is <i>but</i> and <i>so</i> that make it into a story, and once it is a story you will know what you think of it.</p>
<h3>Look for the one that sticks out</h3><p>Two of the three will often get on, and the other one is being awkward. Have another look at that one.</p>
<h3>Then change it</h3><p>Read your sentence again. Is it true? If it is not, put it right. <i>No, I am not stuck. I am waiting for Dave.</i> Good. Nobody had said that before, and now you can ring Dave.</p>
<p>Arguing with it is the best way to use it. The stones do not mind. They have been lying about in a field since the ice went.</p>"""),
        ("throw", "", """<h2>Throw the lot</h2><p>This is another way, for a long evening. You need a cloth that you do not mind, and somewhere that nothing can roll under.</p>
<ol><li>Spread out the cloth. Put a cup down in the middle, draw round it with your finger, and take the cup away. That is <b>you</b>.</li><li>Tip out the whole bag from about as high as a loaf of bread. Not from standing. You will be finding them until Easter.</li><li>Take away all the ones that fell <b>face down</b>. They are not talking today. Take away any that went off the cloth.</li><li>Read what is left, from the middle outwards. The near ones are close to you. The ones at the edge are only passing.</li></ol>
<h3>Look for heaps</h3><p>Two that are touching go together. <i>Horse</i> on top of <i>gift</i> is one thing and not two. Read them as a pair, and see who is on top.</p>
<h3>Look for the gap</h3><p>If there is a big empty bit, what would you have expected to be there?</p>
<h3>Do not do all of them</h3><p>You will have about a dozen face up. Read five, and stop. After that it is only a list.</p>
<h3>Is this one old?</h3><p>No. Throwing things on a cloth is very old, and it is on page @lots@. But near and far, and face up and face down, are what people do now, and the cup is ours.</p>"""),
        ("stuck", "", """<h2>If it makes no sense</h2><p>You asked about your holiday, and you got <i>giant, sore, elk</i>. It happens. There are some things to try.</p>
<ul class="steps"><li><b>Go back to the thing itself.</b> Forget what the name is supposed to mean, and think about a real elk. It is standing in the road. It is not in a hurry. Is there anything like that about this holiday?</li><li><b>Try it as a person.</b> Who do you know that is like this?</li><li><b>Try it as something that somebody said.</b> Who said it, and were they right?</li><li><b>Swap them round.</b> If the snag were the thing to try, would that be better? You are allowed. It is your sock.</li><li><b>Leave it out on the table.</b> Go to bed. Quite often you will see it while you are looking for the milk.</li></ul>
<h3>And if it still does not</h3><p>Then it does not. We counted. With three bags, and three stones, in order, there are <b>37,428</b> different ways that it can come out. They cannot all be about your holiday.</p>
<h3>If it is too good</h3><p>Now and then all three will be so right that the hair stands up on your neck. Enjoy it! But that is luck as well. You will remember it for years, and you have already forgotten the elk. Page @works@ says more about that.</p>"""),
        ("oneaday", "", f"""<h2>One a day</h2><p>You do not need three every time. Put the sock by the kettle. Take out one in the morning, look at the word, and put it in your pocket. At bedtime, see if you met it.</p>
<p>You are not finding out what the day will be like. You are being given something to look out for, and that is all. If it is <i>horse</i>, you will see a horse. They were there yesterday, too.</p>
<h3>Good ones to get on a Monday</h3><table class="plain"><tr><th>Harvest</th><td>{says("ELDER", "Jera", 1)}</td></tr><tr><th>Need</th><td>{says("YOUNGER", "Naud", 2)}</td></tr><tr><th>Water</th><td>{says("ELDER", "Laguz", 2)}</td></tr><tr><th>The person</th><td>{says("SAXON", "Mann", 2)}</td></tr></table>
<h3>It is how to learn them</h3><p>Do not sit down with a list. You will have forgotten it by Friday. If you have one each day, then in a month you will know your row, and each of them will have something of yours stuck to it. That is the one that I had when the boiler went.</p>
<h3>Put it back</h3><p>Do it before you go to sleep. If you leave them about, you will end up with a sock that has six runes in it, and a very repetitive week.</p>"""),
        ("elder", "divide", f"""{painting("tree")}<h2>The Elder Futhark</h2><p class="part">Part two: the runes</p><p>24, for a bag of stones. This is the oldest row that we know of. People had it from about the year 150, or before, until about 750.</p>
<p>About 350 bits of writing in it have been found, and that is <i>all</i>, for six hundred years. They are nearly all short. You could read everything that is left in an evening, and you would not understand most of it, and nor does anybody else.</p>
<p>There is no poem for these. The names were worked out from the later rows, by going backwards, in the way that you could work out somebody’s grandmother if you met enough of the cousins.</p>
<p>So the words here are from the names, and from nothing else. If somebody tells you what a rune <i>really</i> meant to an ancient tribe, ask them who wrote it down.</p>"""),
        *[(f"elder{k // 3 + 1}", "", three("ELDER", k)) for k in range(0, 24, 3)],
        ("younger", "divide", f"""{painting("squirrel")}<h2>The Younger Futhark</h2><p class="part">Sixteen, for a bag of wood</p><p>This is the Vikings’ row. When you see a big stone standing in a field in Sweden, with a snake on it and writing all along the snake, this is what the writing is.</p>
<p>There are two poems for it, one from Norway and one from Iceland. Each rune has a verse, and it tells you what the name means, though it goes about it in a roundabout way. Both of them are in part two in our own words. They are short, and they are worth reading in somebody’s proper translation. Page @sources@ has where.</p>
<p>They come from people who had seen some winters. There is a lot of ice in them, and a good many wolves.</p>"""),
        *[(f"younger{k // 3 + 1}", "", three("YOUNGER", k)) for k in range(0, 15, 3)],
        ("wolf", "", f"""{entry("YOUNGER", 15)}<h2>The odd second line</h2><p>The Norwegian poem has a trick, and once you have seen it you will want to do it yourself. Each verse has two lines. The first is about the rune. The second is about something else altogether.</p>
<p>Money makes a family quarrel, it says. And then: the wolf lives in the forest.</p>
<p>That is the whole verse! Nobody explains the wolf. The birch has the greenest leaves, and Loki was lucky with his tricks. A sore kills children, and death makes people pale. You stand there between the two lines, and your own head builds a bridge. Of <i>course</i> it is the wolf. It is waiting for the quarrel.</p>
<p>That is just what you do with three stones. Somebody was having fun with it in Norway seven or eight hundred years ago. There is a game of it on page @games@.</p>"""),
        ("saxon", "divide", f"""{painting("bag")}<h2>The Anglo-Saxon runes</h2><p class="part">Twenty-nine, for a bag of bone</p><p>When people went over the sea to England, they took their letters with them. Then the language began to move, and they needed more. They added some at the end, so the row got longer here at the same time as it got shorter in the north.</p>
<p>There is one poem, and it is in Old English. It has 29 verses. It is friendlier than the others, and it is fond of people. It likes horses, and good timber, and having a place to live, and it is very firm that you should share.</p>
<p>The only old copy burned in 1731. Page @fire@ has the story. We were very nearly left without this whole part of the book.</p>"""),
        *[(f"saxon{k // 3 + 1}", "", three("SAXON", k)) for k in range(0, 27, 3)],
        ("saxon10", "", f"""{three("SAXON", 27)}<h3>The last verse</h3><p>That one is a hard one to end on. It is about the grave, and it does not dress it up. Nobody has ever been quite sure if that is what the name means, but the verse is plain enough.</p>
<p>If you get it in a reading, it is not about anybody dying. It is a stone in a sock. Things end all the time: jobs, and school, and a winter, and the good biscuits. The poem goes through money and weather and horses and home, and then it stops, because poems do.</p>
<p>If it comes out for somebody who has just lost someone, then put all of them away, and put the kettle on. You do not need a rune for that, and neither do they.</p>"""),
        ("finder", "", f"<h2>Find it by its name</h2>{finder()}"),
        ("same", "", f"""<h2>One letter, three lives</h2><p>Here are some of them side by side, so that you can see how a name wandered off. The letter kept its sound, more or less. The word did not always survive.</p>{same()}
<p>The second one is the best. It is a wild ox in the south. By the time that it got to Iceland they had no wild oxen, and what they did have was drizzle.</p>"""),
        ("tale1", "tale", """<h2>Fifty-one stairs</h2><p class="part">Part three: a whole reading</p><p>It is the Sunday after Christmas. Nell’s mum and dad have been in their new flat since October. It is on the ground floor. Mrs Pell lives on the top one, and there are fifty-one stairs. Nell knows that because she has been counting them.</p>
<p>"She bangs," says Dad. "Six in the morning. One bang, and that is it, and I am awake. You tell her from me that if she does it again, I am coming up there."</p>
<p>Nell goes up. Mrs Pell is eighty-two, and she answers the door as if it had been rude to her.</p>
<p>"Dad says hello," says Nell. "He says that he would like to come up and see you."</p>
<p>"Does he," says Mrs Pell. "You can tell him that I have heard him. He shouts at the ceiling. He can come up here when he has learned some manners, and not before."</p>
<p>Nell goes down.</p>
<p>"She says, any time you like," says Nell.</p>
<p>It has been like this since the middle of November. Nell thinks that she is doing quite well with it.</p>"""),
        ("tale2", "tale", f"""<h2>Twenty-nine bits of bone</h2><p>George made her the bag for Christmas. He got the bones from the butcher, and boiled them for a day, and his kitchen still smells of it. He did the Anglo-Saxon ones, because there are more of them, and he had bones left over.</p>
<p>So that night she tips them back in, and says it. "What do I do about Dad and Mrs Pell?"</p>{hand(*HAND)}
<p>"That is an ash," says George. He is looking at the book. "That is the tree in the story. There is an eagle at the top, and a serpent at the bottom, and they cannot stand each other."</p>
<p>"I know which one is Dad," says Nell.</p><p>"And there is a squirrel that goes up and down with the messages."</p><p>Nell does not say anything.</p>
<p>"What have you been telling them?" says George.</p>"""),
        ("tale3", "tale", """<h2>What she had been telling them</h2><p>She tells him. It takes some time. She does both of the voices.</p>
<p>"So he thinks that she has asked him up," says George, "and that then she bangs on the floor. And she thinks that he has said something nice, and that then he shouts at her."</p>
<p>"I was being <i>kind</i>," says Nell.</p>
<p>"You were. They must each think that the other one is off their head." He picks up the second bone, and gives it to her. "What is it, anyway?"</p>
<p>"What is what?"</p><p>"The bang."</p><p>Nell opens her mouth, and shuts it again.</p>
<p>"You have been up there every week since November," says George. "Has anybody asked her what it is?"</p>
<p>The third one says to ask everybody to supper. Nell looks at it for a while, to see if there is a way round it.</p>
<p>"It is New Year’s Eve on Thursday," she says. "I could do a soup."</p>
<p>"I will bring some chairs," says George. "And Nell? Just tell them that it is soup."</p>"""),
        ("tale4", "tale", """<h2>Soup</h2><p>Mrs Pell comes down all fifty-one stairs in her good shoes, on George’s arm. Dad has put a tie on. They sit at opposite ends. Everybody talks about the soup.</p>
<p>"What is it that you bang?" says Dad, all at once.</p><p>"What is it that you <i>shout</i>?" says Mrs Pell.</p>
<p>"I asked first."</p>
<p>"It is the kitchen window," says Mrs Pell. "It sticks. I have to hit it with my hand. It hurts, if you want to know."</p>
<p>"At six in the morning? What do you want it open for, at six in the morning?"</p>
<p>Mrs Pell has gone a bit pink. She looks down at her spoon. "That is when he comes," she says.</p>
<p>"Who?"</p>
<p>"He has a nut, and he sits on the sill, and he looks at me. And then he goes off down the drainpipe. I expect that you have seen him. He must go right past you."</p>
<p>Dad puts down his bread.</p>
<p>"Little red chap?" he says. "With <i>ears</i>?"</p>"""),
        ("tale5", "tale", """<h2>Nothing to carry</h2><p>He goes up there on New Year’s Day with a plane, and a candle to rub on the frame. He wears the hat. It takes him ten minutes to do the window, and an hour and a half to come down again.</p>
<p>On the Saturday, at six in the morning, there is no bang. Mum says that he was awake anyway. He was lying on his back, listening for it. By a quarter past he had his slippers on.</p>
<p>Nell rings at nine. "Where is he?"</p>
<p>"Upstairs," says Mum. "He has taken the walnuts."</p>
<p>"Is it all right?"</p>
<p>"They are not speaking," says Mum. "They have got the window open, and they are both keeping very still."</p>
<p>Nell has got her coat on already. She was going to come round. She stands there in the hall with her keys.</p>
<p>"Did they say to tell me anything?" she says.</p>
<p>"No," says Mum. "I do not think so, love. Not today."</p>"""),
        ("did", "", """<h2>What the bones did</h2><p>Nothing. They are bits of a cow. But it is worth seeing how it went.</p>
<ul class="steps"><li><b>She asked about herself.</b> <i>What do I do</i> about them. If she had asked what was the matter with Mrs Pell, she would have got a nice story about Mrs Pell, and it would have been wrong.</li><li><b>She looked at the thing.</b> <i>Ash</i> was a tree, and the tree had a squirrel in it. It is not in the verse at all. George had just happened to read page @squirrel@.</li><li><b>She tried on the snag.</b> <i>Your mouth arrived before you did.</i> There were two other people she could have given that to.</li><li><b>She did the last one as it was written.</b> She did look for a way round it.</li></ul>
<h3>The real question</h3><p>It was not on the bones. It was <i>what is the bang?</i> Nobody had asked, in six weeks and about eight trips up the stairs. They were all too busy with what it meant.</p>
<p>That is the thing to watch for in any reading, with stones or cards or bones. If there is somebody who <b>knows</b>, go and ask them.</p>
<h3>Did we cheat?</h3><p>Yes. We looked for three that would make a story, out of 21,924. If it had been <i>hail, sedge, oak</i>, they would have talked about something else, and Dad would be shouting at the ceiling now. You should always ask that about a good story.</p>"""),
        ("others", "", """<h2>Reading for other people</h2><p>Leave the sock where people can see it, and somebody will ask.</p>
<ul class="steps"><li><b>Say that it is a game.</b> Say it first, and not at the end. Some people will be a little bit worried, even if they are laughing.</li><li><b>Let them do it.</b> Their hand, their shake. If you pull out the stones, it is your reading.</li><li><b>Ask before you tell.</b> Say what the word is, and wait. <i>It is ice. Does that sound like anything?</i> Count to ten in your head. It is a long time, and it is where all the good ones come from.</li><li><b>Do not be clever.</b> If you know something about their sister, keep it to yourself.</li><li><b>Never see a disaster.</b> You cannot, for one thing. And they will take it home with them.</li><li><b>Let them have the last word.</b> If they say that it means something else, then it does.</li></ul>
<h3>If it is really serious</h3><p>Put the stones away. Ask how they are, and listen. If it is more than you can help with, help them to find a person whose job it is.</p>
<h3>Do not take money</h3><p>Somebody who pays you will want it to be true, and you will want them to come back. That is how it goes wrong.</p>
<h3>Do not carry it about</h3><p>What they said to you is theirs. There is a squirrel for that, and look at the trouble it makes.</p>"""),
        ("comb", "", f"""<h2>A comb</h2><p class="part">Part four: letters</p><p>One of the oldest bits of runic writing that we can put a date to is on a <b>comb</b>. It was found in a bog, at Vimose in Denmark, and it was made in about the year 160. It has five letters on it.</p>{spelt("ELDER", ["Hagalaz", "Ansuz", "Raido", "Jera", "Ansuz"])}
<p><i>Harja.</i> We have used the shapes from this book, and the ones on the comb are a bit different. It may be the name of the man who owned it. It may be a word for a warrior. Or it may just say <i>comb</i>.</p>
<p>So there you are. The mighty runes come out of the mist of time, and they are on something for getting the knots out.</p>
<h3>And a stone to practise on</h3><p>In 2021 some people were digging up old graves at Hole, in Norway, before a new road and railway went through. They found a lump of sandstone, about a foot across, with scratches on it. The graves are from some time between 50 BC and the year 275, so it may be the oldest runestone in the world.</p>
<p>Some of it might be a name. Some of it is a grid, and some is zigzags. In one place it has the first three letters of the row, F, U and TH. One of the people who studied it said that perhaps somebody was learning.</p>
<p>So that may be how it starts. It is somebody trying out their ABC, and getting as far as C.</p>"""),
        ("mine2", "", """<h2>This is mine</h2><p>What do you do, when you can write and hardly anybody else can? You put your name on your things.</p>
<table class="plain"><tr><th>On a bit of wood</th><td>Eysteinn owns me. <i>Bergen, in Norway.</i></td></tr><tr><th>On the skull of a walrus</th><td>Johan owns it. <i>Also Bergen. We would love to know what happened next.</i></td></tr><tr><th>On a bowl</th><td>Anders made this. <i>Dalarna, in Sweden, 1596.</i></td></tr></table>
<p>There are hundreds of these, and there is something nice about the first one. It is the <i>thing</i> that is talking. Eysteinn owns <b>me</b>. If you found it in the mud, it would tell you who to give it back to.</p>
<h3>Where did the letters come from?</h3><p>Nobody is quite sure. A few of them look very like Roman ones. Look at R, and B, and see. There were other alphabets about as well, in the north of Italy, and all of those go back to the same very old one that ours does. So a rune and the letters in this book are cousins.</p>
<p>Somebody up north saw writing, probably on something that a Roman had, and thought that it was a good idea. And then they made their own, with corners.</p>
<h3>What does the word mean?</h3><p><i>Rune</i> is usually said to come from an old word for a secret, or a whisper. People like that very much. But if you cannot read, all writing is a secret.</p>"""),
        ("bergen", "", """<h2>Come home</h2><p>In July 1955 there was a terrible fire on the old waterfront at Bergen, in Norway. When it was over they dug down into the ground, before they built anything new. And in the wet earth, under eight hundred years of other people, there were <b>sticks</b>.</p>
<p>They were little ones, most of them pine, shaved flat, and they had runes on them. In the end there were about 670 bits of writing. Nobody had expected it. Runes were supposed to be for kings, and for the dead, and these were <i>notes</i>.</p>
<table class="plain"><tr><th>A love letter</th><td>My darling, kiss me.</td></tr><tr><th>A message</th><td>Gyda says that you are to come home.</td></tr><tr><th>A lot of these</th><td>Whose it is.</td></tr><tr><th>Several</th><td>Hail Mary.</td></tr><tr><th>At least one</th><td>that is too rude for this book.</td></tr></table>
<p>There are orders and bits of business. There are the letters of the row, in order, from people who were learning them. There is a wax tablet with a <b>secret letter</b> hidden in the wood underneath the wax. It is trying to get somebody to change sides in a war.</p>
<h3>Think about Gyda</h3><p>Somebody took that stick to a man in a tavern, we should think, and he read it, and dropped it on the floor. And that is all we know about either of them.</p>
<p>It might have been sent last week. He is still not home.</p>"""),
        ("walls", "", """<h2>I was here</h2><p>If you give people a way to write, and a wall, you know what will happen.</p>
<h3>In a tomb</h3><p>There is a great stone tomb in Orkney, called <b>Maeshowe</b>. It was nearly four thousand years old when some Norse people broke into it, in the 1100s. They wrote on the walls. There are about thirty bits of it, and it is one of the biggest lots of runes in one place anywhere.</p>
<ul><li>One says that it was the Jerusalem travellers who broke in. They were off to the crusades, or on their way back.</li><li>Several are about treasure. It was here, and it has gone, and somebody took three nights to carry it out. We have our doubts.</li><li>One is about a fair widow, and how many a woman has gone stooping in here. The way in is very low, so that may be all it means.</li><li>And one says that Ingigerth is the most beautiful of all women. There is a drawing beside it, of a dog with its tongue out.</li></ul>
<h3>In a church</h3><p>Hagia Sophia is in Istanbul, and for a long time it was the biggest church in the world. The emperor had a guard of men from the north. High up on a marble rail, somebody has cut some runes. They are so worn that there is only a bit of a name left. It was <b>Halfdan</b>.</p>
<p>The rest probably said that he carved it. He had gone two thousand miles, and he was in the most beautiful room on earth, and the service must have been quite long.</p>"""),
        ("fewer", "", """<h2>Fewer and fewer</h2><p>Here is something odd. In the 700s the people in the north had 24 letters. Their language was changing, and there were <b>more</b> sounds in it than there used to be. So they needed more letters.</p>
<p>They threw eight away.</p>
<p>By about 800 they had 16. The same rune did for K and for G. Another did for T and for D, and another for B and for P. One of them was U, and O, and W, and Y. If two words sounded different, they could still be written just the same, and you had to work out which was meant.</p>
<p>Nobody knows why. There are a lot of ideas. They were easier to cut, perhaps, or somebody thought that it was neater. But it caught on everywhere, and it caught on quickly, so it must have been good for <i>something</i>.</p>
<h3>It did not hold them up</h3><p>That is the row that has nearly all the great runestones in it. There are thousands of those, and most of them are in Sweden. And most of them say very much the same thing. <i>So-and-so put up this stone for his father. He was a good man.</i></p>
<p>Later on they put dots on some of the runes, so that you could tell a K from a G. That worked well.</p>
<h3>Meanwhile, in England</h3><p>They had the same trouble, and they did what you would do. They made some more.</p>"""),
        ("fire", "", """<h2>The poem and the fire</h2><p>For a long time the best way to learn the runes was in verse, just as you know how many days there are in September.</p>
<h3>From England</h3><p>There was one copy of the Old English poem that anybody knew of. It was hundreds of years old, and it was in the library of a man called Cotton. In October 1731 the house caught fire. People threw books out of the windows. A great many were burned, and that was one of them.</p>
<p>And yet we have it. A few years before, a man called Humfrey Wanley had gone and copied it out, and George Hickes had printed it in a big dull book, in <b>1705</b>. Everything that anybody has written about it since comes from that.</p>
<p>So if you have something that there is only one of, copy it out. Do it before you make the tea.</p>
<h3>From Norway</h3><p>The old book that had this one in it has gone as well. It was from the 1200s. Somebody had copied it out in the 1600s, and that is what we have.</p>
<h3>From Iceland</h3><p>The Icelandic one is in four different manuscripts, and the oldest is from about 1500. It calls things by three names each. So ice is the bark of rivers, and the roof of the wave, and a danger to people who are going to die. It is the same row and it is another set of jokes.</p>
<p>All three of them are out of copyright, and Bruce Dickins put them into English in 1915. That is the one to look for.</p>"""),
        ("whale", "", """<h2>A box, and a poet</h2><h3>The fish that beat up the sea</h3><p>In the British Museum there is a small box, made in the north of England in the early 700s, and covered all over with carving. It is called the <b>Franks Casket</b>. All round the front of it there is a riddle, in runes. It is about a great fish that was driven up on to the shore, and was sorry about it.</p>
<p>And then it gives you the answer. <i>Whale’s bone.</i></p>
<p>The box is made of whale’s bone. The box is telling you what it is made of, as a joke, and it has been doing it for thirteen hundred years to anybody who can read it.</p>
<h3>The poet who hid</h3><p>Hardly any Old English poems have a name on them. But there was a poet called <b>Cynewulf</b>, and we know that because he put his name in four of his, in runes.</p>
<p>He did it cleverly. Every rune has a name, and the name is a word. So where the line wanted the word <i>joy</i>, he did not write it. He put the rune for W, as that is <i>wynn</i>, and <i>wynn</i> is joy. If you read the poem out loud, it makes sense. If you pick out the runes, you get C, Y, N, E, W, U, L, F.</p>
<p>He asks the people who find it to say a prayer for him. He wanted to be sure that God knew who it was from.</p>
<h3>So it was always both</h3><p>A rune is a letter, <i>and</i> it is a word. That is why you can write a name with them, and why you can draw one out of a sock and have something to think about.</p>"""),
        ("late", "", """<h2>The last people</h2><p>You will read that runes died out when the Latin alphabet came. In most places they did, slowly. But nobody told Älvdalen.</p>
<p>It is a valley in the middle of Sweden, a long way up, with its own language. People there went on cutting runes into bowls and beds and barns, and into the measuring stick. When the herders were up on the mountain in the summer, they left notes for each other on bits of wood. There are more than two hundred of them that we know of. Little by little the letters got mixed up with the ordinary ones.</p>
<p>The latest one that has a date on it is a letter, and it is partly in runes, and it is from <b>1906</b>. They had telephones in Stockholm.</p>
<p>Some people think that it had never stopped, all the way from the Vikings. Others think that it did stop, and that somebody got it out of a book and began again. They are still arguing.</p>
<h3>A stick to tell you the day</h3><p>There was one more job for them. All over Sweden people had <b>calendar sticks</b>. The first seven runes were the seven days, over and over, all the way along, with marks for the moon and for the holy days. There are thousands of them in museums. You could hang one by the door, and know when to put the cows out.</p>
<p>People used them until the 1800s. So there must have been farmers who looked at a row of runes every morning, and to them it meant <i>Tuesday</i>.</p>"""),
        ("egil", "", """<h2>Do not do it unless you can</h2><p>There <i>are</i> stories about magic runes. This is the best one, and it is from Iceland, in the saga of Egil. Egil was a poet and a farmer, and he was a terrible man to have to dinner.</p>
<p>He was staying with a farmer called Thorfinn, whose daughter, Helga, was very ill. She could not sleep, and she was wasting away. "Have you tried anything?" says Egil. "We had some runes cut," says Thorfinn. "It was a lad who lives near here. She has been a good deal worse since."</p>
<p>Egil had her lifted out, and he searched the bed. There was a bit of whalebone in it, with runes on. He read them. Then he scraped them off into the fire, and burned the bone, and had all her blankets hung out in the wind.</p>
<p>It turned out that the lad had wanted to marry her, and she would not have him. So he had tried to cut a <b>love</b> charm. And he had got it wrong. He had made her ill, by bad spelling.</p>
<p>Egil made a verse about it. It says that nobody should cut runes who cannot read them. He says that he had seen ten letters on that bone that were not right. Then he cut some new ones, and put them under her pillow, and she got better.</p>
<h3>What is it really about?</h3><p>You could say that it is about magic. We think that it was written by somebody who had to teach people to spell.</p>
<p>And notice what he did first. He looked in the bed, he changed the sheets, and he opened a window.</p>"""),
        ("lots", "", """<h2>Three from a white cloth</h2><p class="part">Part five: and fortunes</p><p>So did anybody in the old days pull runes out of a bag, to see what to do? Here is the one bit of evidence that everybody has. It is from a Roman, Tacitus, who wrote a book about the people of Germany in about the year <b>98</b>. This is what he says that they did.</p>
<ol><li>They cut a branch from a tree that bears fruit, and chop it into little strips.</li><li>They put a different <b>mark</b> on each one.</li><li>They scatter them on a white cloth, anyhow.</li><li>If it is about everybody, the priest does the next bit. If it is about a family, the father does.</li><li>He prays, and he looks up at the sky, and he picks up <b>three</b>, one at a time.</li><li>He says what they mean, from the marks.</li><li>If the answer is no, that is it for the day. They do not ask again. If it is yes, they check it another way.</li></ol>
<p>We like number seven a great deal.</p>
<h3>They checked it with horses</h3><p>He says that they watched the birds as well, as the Romans did. But what they trusted most was some white horses. They lived in a wood, and never did any work. The king and the priest walked along beside them, and listened to how they snorted.</p>
<p>There is no horse in your sock. There is a rune for one. It is not the same.</p>"""),
        ("marks", "", """<h2>Were they runes?</h2><p>It is just what you want him to say, and he does not say it. The word that he uses is <i>notae</i>, and that is <b>marks</b>. It could be letters. It could be a cross, and a circle, and a thing like a fish.</p>
<ul class="steps"><li><b>It might have been runes.</b> The oldest that we have are from about that time, or a little later. People could have been using them on wood for a good while, and wood rots.</li><li><b>It might not.</b> Most scholars say that you cannot tell. One English translation just put in the word <i>runes</i>, and a lot of people read that one.</li><li><b>He had never been there.</b> At any rate, nobody can show that he had. He got it from other people’s books, and from talking to soldiers.</li></ul>
<h3>And after that?</h3><p>There is <b>nothing</b>. In all the sagas, and the poems, and the laws, and on all those thousands of stones, we have not found one clear story of somebody who shakes up runes to see what is coming. There are runes for magic, like Egil’s. There are people who throw lots. There are wise women, who sit on a high chair and are given a good dinner. The runes and the lots are never plainly in the same place.</p>
<p>So when a shop tells you that this is the <i>ancient Viking oracle</i>, what it has got is one Roman, one white cloth, and a word that means marks.</p>
<h3>Does it matter?</h3><p>We do not think that it does, as long as you say so. People have always liked to shake something, and look at what falls out. You are doing a new thing with some old letters. It is quite all right to do a new thing.</p>"""),
        ("tree", "", """<h2>Nine nights on a tree</h2><p>Where did they think that runes came from? There is a story, and it is a strange one. It is in an old poem called <i>Hávamál</i>, and it is Odin who tells it.</p>
<p>He was the cleverest of the gods, and it was never enough for him. He says that he hung on a windy tree for nine whole nights, with a wound from a spear. Nobody gave him anything to eat, and nobody gave him a drink. He says that it was a gift from himself, to himself. And at the end of it he looked down, and saw the runes, and he snatched them up, <b>screaming</b>, and fell off.</p>
<p>It does not say that he made them. They were there already, underneath, and you had to be hanging upside down in the dark to see them.</p>
<h3>Learning to read</h3><p>If you can remember learning to read, you may think that he has got it about right.</p>
<h3>How we come to have it</h3><p>That poem, and a good many more, is in <i>one</i> small brown book with 45 leaves. It was written in Iceland in the 1270s. Nobody knows who had it for the first three or four hundred years. In 1643 a bishop got hold of it, and he sent it to the king of Denmark.</p>
<p>Iceland wanted it back, and in 1971 the Danes gave it back. They would not put it on an aeroplane, in case it crashed. It went home by <b>ship</b>, with soldiers to look after it.</p>"""),
        ("squirrel", "", """<h2>The squirrel</h2><p>In the middle of the world, there is a tree. It is an ash, and it is called <b>Yggdrasil</b>. It is so big that it holds everything together. There is an eagle right at the top, and a serpent at the bottom that chews on the root.</p>
<p>They do not like each other. They have never met. And there is a squirrel, and he is called <b>Ratatoskr</b>, and he runs up and down all day and tells each of them what the other one said.</p>
<p>In the poem that is all. He brings down the eagle’s words. But about 1220 Snorri Sturluson, who was an Icelander, wrote a book to explain the old stories, and he says what sort of words they are. He says that they are <i>spiteful</i>.</p>
<h3>What is he for?</h3><p>Nobody knows. One scholar says that he is probably just there to make the picture nicer, as there <i>are</i> squirrels in trees. His name may mean something like <i>drill-tooth</i>, and that is a good name for a squirrel.</p>
<p>We think that whoever put him in had lived in a small village.</p>
<h3>So why is he on our bag?</h3><p>We needed a picture for the front of the machine, and we did not want a rune by itself. The next pages are about why. Then we thought, who would know about messages that go up, and come down, and are not quite the same when they get there?</p>
<p>He has only one thing to say in his defence, and it is that everybody was very pleased to see him.</p>"""),
        ("dark", "", """<h2>The man who could not see</h2><p>Now for the bad bit. It is short.</p>
<p>In 1902 a writer in Vienna called Guido von List had an operation on his eyes. He could not see for eleven months. While he was in the dark, he said, the runes came to him, and he saw what they had really meant.</p>
<p>There were <b>18</b> of them. That is not any of the rows in this book. He took the sixteen that the Vikings had, changed them a little, and put on two more, and one of those was never a rune at all. In 1908 he made a book of it. He said that they were the oldest and truest ones, and that they had belonged to a race of noble priest-kings, who were his own ancestors.</p>
<p>There had not been any priest-kings. He wanted there to have been.</p>
<h3>Who read it</h3><p>Some of the people who read it wanted that too. They thought that they were better than everybody else, and here was an old alphabet that said so. It went from them to the Nazis, and Himmler put runes on the collars, and the flags, and the rings of the SS.</p>
<p>So they went on to the uniforms of people who murdered millions. And there are groups who still wear them for that now.</p>
<h3>What had the runes done?</h3><p>Nothing. They had been on combs, and walrus skulls. They said <i>Eysteinn owns me</i>, and <i>kiss me</i>, and <i>come home</i>. There is not one word in all that old writing about a pure race of anything.</p>"""),
        ("badges", "", """<h2>How to be careful</h2><p>So these are letters, and some of them have been used as badges by people who hate. You ought to know which, and it is not hard to do it properly.</p>
<h3>Which ones</h3><p>These are the ones that are used the most. We have said so beside each of them in part two.</p>
<ul><li><b>Othala</b>, and <b>Ethel</b>, which is the same one in England.</li><li><b>Algiz</b> and <b>Eolhx</b>, and <b>Madr</b>, which is the same shape in the Younger row. They called it the <i>life rune</i>, and the other way up, which is <b>Yr</b>, was death. That was made up as well.</li><li><b>Tiwaz</b>, with <b>Tyr</b> and <b>Tir</b>.</li><li><b>Sowilo</b>, <b>Sol</b> and <b>Sigel</b>, most of all when there are two side by side.</li></ul>
<h3>What it means if you see one</h3><p>By itself it does not tell you. The Anti-Defamation League, which keeps a list of these things, says that plenty of people use runes and mean no harm at all, and that you have to look at what is round it. In a museum, or a bag with 23 others, it is a letter. On a flag at a march, it is not.</p>
<h3>What we do, and you could too</h3><ul><li>Show it with its name, and with the rest of its row.</li><li>Do not wear one of those by itself, or put it on your van. You know what you mean, and the person across the street does not.</li><li>If somebody asks, tell them about the comb.</li></ul>
<p>We thought about leaving them out of the bag. But then those people would have got to keep them. They are for writing <i>sun</i>, and <i>home</i>.</p>"""),
        ("shop", "", """<h2>The bag in the shop</h2><p>So who first sold them in a bag? It is newer than you would think. It is newer than some of the people who are reading this.</p>
<p>In the 1970s there were a lot of new books about old magic. In 1974 an English writer, Murry Hope, put runes in one about telling fortunes, and there were <b>25</b> tiles in her set. That is the 24 old ones, and a blank.</p>
<p>In 1978 she gave a set to an American, Ralph Blum. In <b>1982</b> he brought out <i>The Book of Runes</i>, and it came with its own little bag. It went everywhere. If you have seen rune stones in a shop, beside the crystals and the wind chimes, it is because of that.</p>
<h3>He asked another book</h3><p>There is no old book that tells you what an Elder rune means in a reading, as we have said. So Blum got help from one that he did know, and that was the <i>I Ching</i>. It is Chinese. A lot of what you will read about the ancient wisdom of the north came by way of China.</p>
<h3>The blank one</h3><p>He said that it was Odin’s, and it stood for what cannot be known. It is quite a nice idea. But a rune is a letter, and a blank is not one. It is as if you bought a set of alphabet fridge magnets, and one of them was a bit of plain fridge.</p>"""),
        ("works", "", """<h2>Does it work?</h2><p>Nobody has shown that it does. It will <i>feel</i> as if it does, and it is worth knowing why, as it is the same for cards and stars and tea leaves.</p>
<h3>The words are wide</h3><p>What sort of week does not have a <i>journey</i> in it, or a <i>need</i>? Every rune is a thing that all people have. That is why the row is so good to think with, and it is why it can never be wrong.</p>
<h3>You do the joining</h3><p>If you give somebody three things, they will make a story. You cannot stop them. The wolf lives in the forest, and there you are already, thinking about that quarrel.</p>
<h3>You keep the good ones</h3><p>You will tell people about the day when the stones were right. On the other days you just got <i>elk</i>, and you put it back.</p>
<h3>How to find out</h3><p>Get a friend to draw three stones for you, and three more for nobody at all. They write down what each lot says, and do not tell you which is which. You say which is yours. If you do it ten times, you should be right about five times by luck. If you get nine, do it all again. If you get nine <i>again</i>, please write to us.</p>
<h3>So why do it?</h3><p>Because you stopped, for ten minutes, and you looked at the thing. You said it out loud. Somebody asked you a question, and waited to hear what you would say. It does not happen to people very often. If it takes a sock, then it takes a sock.</p>"""),
        ("pocket", "", f"""<h2>There is one in your pocket</h2><p>You have probably got some runes on you now. Get out your telephone, and find the sign for <b>Bluetooth</b>.</p>{spelt("YOUNGER", ["Hagall", "Bjarkan"])}
<p>It is these two, one on top of the other. They are H and B, for Harald Bluetooth. He was a king of Denmark a thousand years ago, and he got the Danes and the Norwegians to join up. In the 1990s some engineers were trying to get telephones and computers to join up. One of them, Jim Kardach, had been hearing about Vikings, and he said that they could call it after him until somebody thought of a proper name.</p>
<p>Nobody ever did.</p>
<h3>And this one is a fake</h3><p>In 1898 a farmer in <b>Minnesota</b> found a stone, all tangled up in the roots of a tree. It had runes on it. They said that some Norsemen had been there in 1362, a long way from the sea, and that ten of them were dead.</p>
<p>The farmer was from Sweden. The people who study runes looked at it, and at the words, and said that it was not from 1362. It was from about 1898. Nearly everybody who knows about it has said so ever since. It has a museum all to itself, and there is a very big statue of a Viking in the town.</p>
<h3>They are still being added to</h3><p>Runes went into the list of letters that every computer has to know in 1999. So you can send one in a message. Send somebody the horse, and see what they say.</p>"""),
        ("machine", "", """<h2>Or let the machine do it</h2><p>There is a RUNON for the Atari 2600, a games console from 1977. It has all three bags. You hold down the button, and the bag shakes, and when you let go a stone comes out. Then the rune is cut while you watch.</p>
<p>Which one you get depends on when you let go, to a sixtieth of a second. So it is your hand that does it, as it is with the sock. Nobody can do it on purpose. We had to write a program to do it for us, for the pictures.</p>
<p>It has all the short sayings in part two, the ones in the boxes. There was not room for the rest. The whole thing is smaller than one of the photographs in your telephone, and the squirrel takes up a good deal of it.</p>
<p>You can play it on a web page, for nothing, at <a href="https://runon-2600.retroverse.studio/">runon-2600.retroverse.studio</a>.</p>
<h3>Or half and half</h3><p>If you have a sock, but you have lost this book, that page can help. Tell it which stones you drew, at <a href="https://runon-2600.retroverse.studio/report.html">runon-2600.retroverse.studio/report.html</a>, and it will look them up. You can write down what you asked, and keep it. It stays on your own machine, and we never see it.</p>
<h3>Which is better?</h3><p>The sock. It has a noise that you can feel in your arm. But the machine never loses one under the sofa.</p>"""),
        ("games", "", """<h2>Games</h2><h3>The wolf lives in the forest</h3><p>For two or more. The first one draws a rune, and says something true about it. <i>Ice is slippery.</i> The next one says something true that has <b>nothing to do with it</b>. <i>My aunt has two pianos.</i> Then everybody has to look wise, and nod. Whoever laughs first draws the next one.</p>
<h3>Squirrel</h3><p>For three. One is the eagle, and goes upstairs. One is the serpent, and stays at the bottom. The squirrel carries the messages, and may change <b>one word</b> each time. See how long it takes before there is a war. Then swap round, and see if you can make peace.</p>
<h3>It owns me</h3><p>For a rainy afternoon. Go round the house, and write a label for things, as if they could talk. <i>Eysteinn owns me. Johan owns me, and he has never once cleaned me.</i></p>
<h3>Nobody knows</h3><p>For two or more. <b>Pertho</b> is the rune that nobody can explain. Everybody writes down what it meant, and makes it sound like a professor. Read them out, and vote. The real ones are a dice cup, a pear tree and a chess piece, so you will not find it hard to win.</p>
<h3>True story</h3><p>For four or more, and best in the dark. Pass the sock. You take one, and you have to tell something that really happened to you, with that thing in it. <i>Hail</i> is easy. <i>Birch</i> takes a minute. Everybody has got one about a thorn.</p>"""),
        ("words", "", """<h2>Long words</h2><dl class="words"><dt>Bind rune</dt><dd>Two or more runes cut on top of each other, to save room, or to be clever.</dd>
<dt>Bracteate</dt><dd>A thin gold pendant, stamped on one side. The Elder row is on one from Vadstena. Somebody stole it from a museum in 1938, and it has never been found.</dd>
<dt>Futhark, futhorc</dt><dd>A row of runes. The first six letters.</dd>
<dt>Grain</dt><dd>The way that the lines go in a bit of wood.</dd>
<dt>Lots</dt><dd>Things that you mix up and draw, so that nobody has to choose. <i>A lot</i>, and <i>lottery</i>, are the same word.</dd>
<dt>Notae</dt><dd>Marks. It is Latin, and it is a nuisance.</dd>
<dt>Rune</dt><dd>A letter, with a name that is also a word.</dd>
<dt>Runologist</dt><dd>Somebody who studies them. They spend a lot of their time in the rain, looking at a rock from the side.</dd>
<dt>Runestone</dt><dd>A big stone that stands outdoors, with writing on it. The small ones in a bag are only called that by the people who sell them.</dd>
<dt>Saga</dt><dd>A long story from Iceland. It is always about a quarrel.</dd>
<dt>Runon</dt><dd>What we called the machine. It is also what this sentence would be if we did not stop it here.</dd></dl>"""),
        ("own", "own", f"""<h2>What came out</h2><p>Write down what you asked first. Fill in the last box a week later, and be honest.</p><table class="people"><tr><th>When</th><th>What I asked</th><th>The three</th><th>What happened</th></tr>{empty(11, 4)}</table>"""),
        ("own2", "own", f"""<h2>And some more</h2><table class="people"><tr><th>When</th><th>What I asked</th><th>The three</th><th>What happened</th></tr>{empty(12, 4)}</table>"""),
        ("own3", "own one", f"""<h2>One a day</h2><p>For the sock by the kettle.</p><table class="people"><tr><th>When</th><th>The rune</th><th>Did you meet it?</th></tr>{empty(16, 3)}</table>"""),
        ("yours", "own", f"""<h2>Your own words</h2><p>For when you have thought of something better than we did.</p><table class="people yours"><tr><th>The rune</th><th>What it is to me</th></tr>{empty(13, 2)}</table>"""),
        ("ours", "", """<h2>Which parts are ours</h2><p>It is easy to mix up what is old and what somebody thought of last week, so here it is, sorted out.</p>
<table class="plain"><tr><th>Old</th><td>The letters, and the order that they are in.</td></tr><tr><th></th><td>The names of the English and the Norse ones, and their verses.</td></tr><tr><th></th><td>Taking up three, one at a time, from a white cloth. That was with <i>marks</i>.</td></tr><tr><th></th><td>The tree, the eagle, the serpent and the squirrel.</td></tr><tr><th>Worked out</th><td>The names of the Elder ones.</td></tr><tr><th>From the 1970s</th><td>Runes in a bag, with a meaning for each, to tell your fortune.</td></tr><tr><th>Ours</th><td>How it is, the snag, and something to try.</td></tr><tr><th></th><td>All the advice, and all the short sayings.</td></tr><tr><th></th><td>Stone, wood and bone for the three rows. They really cut them on all three, but anybody could use any.</td></tr><tr><th></th><td>What our squirrel looks like, and the idea that he looks after the bag.</td></tr><tr><th></th><td>Nell, and Mrs Pell, and the window.</td></tr></table>
<p>If you make up some of your own, write them in on page @yours@. That is how the rest of it got here.</p>"""),
        ("about", "", """<h2>About this book</h2>
<p>RUNON is made by RetroVerse Studios with the help of generative AI models, under the direction of Michael Borck. The models wrote the words of this book, and the program that lays out its pages and draws its runes. An image model painted the cover, and the tree, the squirrel and the bag in part two. Michael asked for a beginner’s book, like the ones that the other machines have, and for the tree and the squirrel to be our own. The full account is at <a href="https://runon-2600.retroverse.studio/ai-use.html">runon-2600.retroverse.studio/ai-use.html</a>.</p>
<p>Mistakes may remain. If you find one, please <a href="https://github.com/retroverse-studios/runon-2600/issues">open an issue or send a pull request</a>.</p>
<h3>Who is in it</h3><p>Nell, George, Mrs Pell, and Nell’s mum and dad are made up. The people in parts four and five are real, apart from the gods, the eagle, the serpent and the squirrel. Egil was probably real. We are not sure about the whalebone.</p>
<h3>The others</h3><p>RUNON is the last of the eight <a href="https://fortune.retroverse.studio/">Fortune Machines</a>. George and Nell are in the books about <a href="https://numeron.retroverse.studio/numeron-book.pdf">numbers</a>, <a href="https://astron.retroverse.studio/astron-book.pdf">stars</a>, <a href="https://sablon-2600.retroverse.studio/sablon-book.pdf">sand</a> and <a href="https://bioron-2600.retroverse.studio/bioron-book.pdf">biorhythms</a> as well. The hat is in that last one.</p>
<h3>You may copy it</h3><p>This book is under <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/">CC BY-NC-SA 4.0</a>. You may print it, share it and change it, if you say where it came from, share it the same way and do not sell it. The pages are A5, so two fit on a sheet of A4.</p>
<p>It is all for fun.</p>"""),
        ("sources", "", """<h2>Where it came from</h2>
<p class="fine"><b>The poems.</b> Bruce Dickins, <i>Runic and Heroic Poems</i>, 1915, at <a href="https://en.wikisource.org/wiki/Rune_poems">Wikisource</a>. The verses are told here in our own words. Wikipedia on the manuscripts and the fires.</p>
<p class="fine"><b>The oldest ones.</b> The Museum of Cultural History in Oslo, and the journal <i>Antiquity</i>, 2025, on the stone from Hole. Wikipedia on the Vimose comb, the Elder and Younger Futhark, and the Vadstena bracteate.</p>
<p class="fine"><b>Bergen.</b> Wikipedia on the Bryggen inscriptions. Numbers B001, B004, B017, B149 and B368 are the ones here.</p>
<p class="fine"><b>Walls.</b> The Ness of Brodgar project, the University of the Highlands and Islands, and the Viking Ship Museum in Roskilde, on Maeshowe. Wikipedia on Hagia Sophia.</p>
<p class="fine"><b>England.</b> Wikipedia on the Franks Casket and on Cynewulf.</p>
<p class="fine"><b>Älvdalen, and the sticks.</b> <i>ScienceNordic</i>. Wikipedia on Dalecarlian runes and runic calendars.</p>
<p class="fine"><b>Egil.</b> <i>Egil’s Saga</i>, in W. C. Green’s translation of 1893, and the Icelandic text.</p>
<p class="fine"><b>Lots.</b> Tacitus, <i>Germania</i>, chapter 10, translated by Church and Brodribb. An article in the <i>Rheinisches Museum</i> on what the marks were.</p>
<p class="fine"><b>The tree.</b> <i>Hávamál</i>, <i>Grímnismál</i>, and Snorri’s <i>Edda</i>. Wikipedia on Ratatoskr and on the Codex Regius.</p>
<p class="fine"><b>List, Hope and Blum.</b> Wikipedia on Guido von List, Armanen runes and runic magic. The <a href="https://www.adl.org/resources/hate-symbols/search">Anti-Defamation League</a> on the badges.</p>
<p class="fine"><b>Your pocket.</b> The makers of Bluetooth on its name. Wikipedia on the Kensington stone and on Unicode.</p>
<p class="fine"><b>What we could not find a good source for</b> is on a list at <a href="https://runon-2600.retroverse.studio/to-check.html">runon-2600.retroverse.studio/to-check.html</a>.</p>"""),
        ("back", "back", ""),
    ]


CONTENTS = [("start", "Two minutes"), ("which", "Part one: the bag"), ("shake", "Shake, and take three"), ("elder", "Part two: the Elder runes"), ("younger", "The Younger runes"), ("saxon", "The Anglo-Saxon runes"),
            ("tale1", "Part three: a whole reading"), ("others", "Reading for other people"), ("comb", "Part four: letters"), ("bergen", "Come home"), ("lots", "Part five: and fortunes"), ("squirrel", "The squirrel"),
            ("badges", "How to be careful"), ("works", "Does it work?"), ("games", "Games"), ("words", "Long words"), ("own", "Pages to fill in"), ("sources", "Where it came from")]
