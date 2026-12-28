import re
import json,datetime,html as H
# Each week: venue (text, script key, venue name), planner (name, key), instagram, blog, also [(text, key or None, fill)]
W=[
 (("Headwaters Center: brochures and a hello (in your Gmail Drafts)","drafts","Headwaters Center"),("Flora Moon Events","drafts"),"Nothing new this week. The catch-up wedding posts start 14 December.","",[("Monthly check (1 Dec)",None,"")]),
 (("Evergreen Lake House: brochures and the spring showcase","drafts","Evergreen Lake House"),("Harper Bond Events","drafts"),"Catch-up wedding posts are your Instagram this week. Nothing else to post.","",[("Post “2027 dates are open” on your home page, Instagram, Facebook and your Google profile. Engagement season starts now.",None,"")]),
 (("Baldoria on the Water: ask for a meeting with your album","venue_meeting","Baldoria on the Water"),("Mag Events","drafts"),"Catch-up wedding posts are your Instagram this week. Nothing else to post.","",[]),
 (("Holiday thank-you note to your top venues. Baldoria sent you a holiday card on 9 December, so start there","holiday",""),("Holiday thank-you notes to the planners you worked with this year","holiday"),"Favorite moments of 2026","",[]),
 (("The Vista at Applewood: ask when the tastings are, and offer to bring your marketing kit and set out your canvas","applewood_tasting","The Vista at Applewood"),("Open your Gmail Drafts. If any of the plan’s notes are still there, send them today","drafts"),"Catch-up wedding posts are your Instagram this week. Nothing else to post.","",[("Monthly check (1 Jan)",None,"")]),
 (("Mount Vernon Canyon Club: nothing to send. You’re in their 6 March tasting event, so put it on your calendar now",None,"Mount Vernon Canyon Club"),("Islagant Co. Events & Design","planner_note"),"Catch-up wedding posts are your Instagram this week. Nothing else to post.","Evergreen Lake House Wedding Guide (on your venue page)",[("Golden Wedding Show: if Yeti or Knot hasn’t answered, follow up on how you can help with the 2027 show","yeti","")]),
 (("The Golden Hotel: “It’s Been a While” email and your Golden Hotel post","venue_while","The Golden Hotel"),("Yeti or Knot Events","planner_collab"),"Catch-up wedding posts are your Instagram this week. Nothing else to post.","",[("Apply for The Wedding Gathering, Denver, 28 Feb","show_ask",""),("Optional: Mighty Argo (new)","venue_new","Mighty Argo")]),
 (("Table Mountain Inn: “It’s Been a While” email and your Table Mountain Inn post","venue_while","Table Mountain Inn"),("TeeLee Floral and Events","planner_collab"),"A Headwaters Center wedding (collab: Mag Events)","Best Places for Wedding Photos in Golden",[]),
 (("Headwaters Center: send your newest post and photos of their space","venue_newpost","Headwaters Center"),("Flora Moon Events","planner_collab"),"A Fossil Trace wedding (collab: TeeLee)","",[("Ask Hudson Gardens about its March showcase","show_ask",""),("Warm contact: the DJ at Quality Mobile Sound","warm","")]),
 (("Evergreen Lake House: newest post, confirm the spring showcase","venue_showcase","Evergreen Lake House"),("KM Flowers & Events","planner_note"),"A Mount Vernon wedding (collab: Exquisite Events)","Headwaters Center Wedding Guide (on your venue page)",[("Monthly check (1 Feb)",None,"")]),
 (("Baldoria on the Water: ask for the next open house date","show_ask","Baldoria on the Water"),("Kaitlin Shea Weddings","planner_note"),"Florals and details from three weddings (collab: florists)","",[("Warm contact: Denver Botanic Gardens follow-up","warm",""),("Optional: The Manor House (new)","venue_new","The Manor House")]),
 (("The Vista at Applewood: newest post and brochures","venue_newpost","The Vista at Applewood"),("Mag Events","planner_collab"),"Meet the photographer: how Kevin works","Why Engagement Photos Are Worth It",[("Anniversary emails to spring 2026 couples","anniversary","")]),
 (("Mount Vernon Canyon Club: drop off your marketing kit, brochures and business cards by Wednesday 3 March, for their 6 March tasting event. Their event coordinator asked for them before the event","venue_brochures","Mount Vernon Canyon Club"),("Harper Bond Events","planner_collab"),"An Evergreen Lake House wedding (collab: Flora Moon or Paige Lane)","",[("Golden Wedding Show (late Feb, confirm date)",None,""),("The Wedding Gathering, 28 Feb",None,"")]),
 (("The Golden Hotel: brochures, ask about their list","venue_brochures","The Golden Hotel"),("Paige Lane Designs","planner_collab"),"Planning tip: spring weather in Colorado","What to Ask Before You Book a Wedding Photographer",[("Monthly check (1 Mar)",None,"")]),
 (("Table Mountain Inn: brochures, ask about the Golden Wedding Show","venue_brochures","Table Mountain Inn"),("Exquisite Events & Productions","planner_collab"),"A Headwaters Center wedding (collab: Exquisite Events)","",[("Optional: Red Rocks Park","venue_new","Red Rocks Park")]),
 (("Headwaters Center: spring check-in and brochures","venue_brochures","Headwaters Center"),("A new planner a venue told you about","planner_new"),"Announce spring mini engagement sessions","Why You Want a Second Photographer",[("Set spring mini session dates",None,"")]),
 (("Evergreen Lake House: pack for the spring showcase","venue_showcase","Evergreen Lake House"),("Islagant Co. Events & Design","planner_collab"),"Trial Reel: getting ready, behind the scenes","",[("Pack for the showcase (Clients tab checklist)",None,"")]),
 (("Baldoria on the Water: spring check-in","venue_brochures","Baldoria on the Water"),("Yeti or Knot Events","planner_note"),"Share the Evergreen Lake House guide","Boettcher Mansion Wedding Guide (on your venue page)",[("Evergreen Lake House spring showcase (late Mar or early Apr)",None,""),("Monthly check (1 Apr)",None,"")]),
 (("The Vista at Applewood: bring the marketing kit and brochures to a tasting, with your canvas on the table","venue_brochures","The Vista at Applewood"),("Flora Moon Events","planner_note"),"A Red Rocks wedding","",[("Optional: Willow Ridge Manor (new)","venue_new","Willow Ridge Manor")]),
 (("Mount Vernon Canyon Club: share a new wedding","venue_newpost","Mount Vernon Canyon Club"),("TeeLee Floral and Events","planner_note"),"Why we’ve never sent a substitute","Getting Married in Golden (the Visit Golden guest post with LANZ Photography)",[("Warm contacts: Denver Botanic Gardens, Blackstone, the library","warm","")]),
 (("The Golden Hotel: share a new wedding","venue_newpost","The Golden Hotel"),("Mag Events","planner_note"),"A Baldoria on the Water wedding","",[]),
 (("Table Mountain Inn: share a new wedding","venue_newpost","Table Mountain Inn"),("A new planner a venue told you about","planner_new"),"Your first spring wedding (collab: all vendors)","Your first spring 2027 wedding",[("Monthly check (1 May)",None,"")]),
 (("Headwaters Center: share a new wedding","venue_newpost","Headwaters Center"),("Paige Lane Designs","planner_note"),"Engagement session favorites (only one, then back to weddings)","",[("Anniversary emails to summer 2026 couples","anniversary",""),("Optional: Christies of Genesee open house","venue_new","Christies of Genesee")]),
 (("Evergreen Lake House: share your newest post","venue_newpost","Evergreen Lake House"),("Harper Bond Events","planner_note"),"Love in Colorado: your LGBTQ+ weddings","Love in Colorado: your LGBTQ+ weddings",[]),
 (("Baldoria on the Water: share a new wedding","venue_newpost","Baldoria on the Water"),("Exquisite Events & Productions","planner_note"),"A caterer collab: setups from three weddings","",[]),
 (("The Vista at Applewood: share a new wedding","venue_newpost","The Vista at Applewood"),("A new planner a venue told you about","planner_new"),"Your newest real wedding (collab)","Your newest real wedding",[]),
]
W.insert(0,(("Catch-up week: work down the Catch-Up List on the Start page","drafts",""),("Send the planner drafts to Flora Moon Events, Paige Lane Designs and Exquisite Events & Productions","drafts"),"Nothing new. Delete and repost the Baldoria post if you haven’t yet.","",[]))
W[0][4].insert(0,("Monday: Facebook: Post the holiday minis in Golden Colorado Neighbors and Friends today. The group only allows business posts on Mondays, so this is the only chance before Saturday. Copy the post under “See the message,” add your booking page link, and post it with two or three of your best family photos, winter or holiday ones if you have them (Instagram tab, Holiday Minis)","fb_holiday",""))
W[0][4].insert(0,("Monday: Booking page: Before the Facebook post, make a booking page in Google Calendar, signed in to your Berg Berg Gmail: 20 minutes, Saturday 5 December only, four start times (2:30, 3:00, 3:30 and 4:00), one family per time. Send each family a $250 invoice in ShootProof when they book, due before Saturday (Instagram tab, Holiday Minis)",None,""))
W[1][4].insert(0,("Monday: Holiday minis: If you shot holiday minis on Saturday, send each family five or six edited favorites today, so they have time to order cards. Then ask each family for a Google review (Instagram tab, Holiday Minis)",None,""))
W[0][4].insert(0,("Thursday: Couples: Send vendor picks to every couple you’ve booked. For couples with no planner, recommend Yeti or Knot Events and tell them about your partnership and her perk (Clients tab, After They Book)",None,""))
W[0][4].insert(0,("Monday: Planner: Send your reply to Jessica at Yeti or Knot Events before you write to any couples. It’s in your Gmail Drafts, in her “Recommended Vendor List” thread. Pick the perk in the brackets (an extra hour or a parent album), delete the other, and send","drafts",""))
W[0][4].insert(0,("Monday: renew your WPJA membership first. It expired 9 November, and you need it to keep your top 10 in Colorado (Calendar tab, WPJA Contests, has the link)",None,""))
W[0][4].insert(1,("Monday: Contract: Before your 1:00 meeting, write up the contract in ShootProof for the 1 May 2027 wedding: date, venue and names filled in, package and price left blank. At the meeting, fill in the package they pick and send it before they leave, with the retainer invoice. Then add the package and price to the 2027 rows in your Wedding client list and change “4 weddings booked” to 5",None,""))
# Website hour: one hour a day, Monday to Friday, until the website and listings are fixed (Michelle, 29 Nov 2026)
OLD="Old posts: settings, SEO image and alt text, with Claude (website prompt step 3, Blog tab, Fix Old Posts)"
LONG="Short posts: make five longer, with Claude (website prompt step 6)"
WEB=[
 ["Listings: sign in to Zola, The Knot, WPJA and Visit Golden in Chrome. Then copy the prompt in “Let Claude Fix Them” and paste it into Claude. Claude updates each listing while you watch and asks before saving",
  "Vendor page: take off the four planners and Rhize, add Exquisite Events and Denver Botanic Gardens (website prompt steps 1 and 2)",
  "Broken links on your website (website prompt step 5)",
  "Headings on the home and packages pages, delete the leftover template pages, run the Squarespace SEO checker (SEO tab)",
  "Contact form: “Your name” and “Your partner’s name,” plus “How did you hear about us?” Then check the ShootProof questionnaire and contract"],
 ["Home, About and contact page words (SEO tab), plus “2027 dates are open” on the home page",
  "Claim Yelp and Bing Places, and set up Bing Webmaster Tools (SEO tab)",
  "Google Business Profile: services, prices, the LGBTQ+ friendly setting, new photos",
  "Venue page intros for Evergreen Lake House, Headwaters Center and Boettcher Mansion",
  OLD],
]+[[OLD,LONG,OLD,LONG,OLD] for _ in range(6)]+[
 ["Run the Squarespace SEO checker. If posts still need alt text or more words, keep going. If not, the website hour is done."]]
# Catch-up weddings: one a day, oldest first, blog post plus Instagram collab (Michelle, 29 Nov 2026)
# 13 Dec 2026 check: none posted yet, so two a week instead of one a day (14 Dec to 4 Jan)
# 27 Dec 2026 check: still none posted, so two a week from 5 to 21 January (Tuesday and Thursday)
CATCH=[(5,"Tuesday","Douglas County Courthouse, 12 Dec 2025"),(5,"Thursday","Boettcher Mansion, 8 Aug 2026"),(6,"Tuesday","Evergreen Lake House, 29 Aug 2026"),(6,"Thursday","Boettcher Mansion, 17 Sept 2026"),(7,"Tuesday","Boettcher Mansion, 26 Sept 2026"),(7,"Thursday","Evergreen Lake House, 31 Oct 2026")]
for wi,day,wed in CATCH:
    W[wi][4].append((f"{day}: Catch-up wedding, {wed}: brain dump to Claude, post the blog, then an Instagram carousel that tags every vendor and invites them as collaborators (Blog tab)",None,""))
# 27 Dec 2026 check: venue planner outreach not started, so it starts again in the week of 11 Jan
for wi,t in [(6,"Venue planners: Arrowhead Golf Club. Send the wedding team your gallery, ask about their photographer list, and ask Jessica for an intro (Planners tab, Venue Planner Partnerships)"),(7,"Venue planners: two Headwaters Center coordinators from their preferred list, with your Headwaters posts (Planners tab)"),(8,"Venue planners: the Evergreen Lake House planners and Serendipity, with your Lake House posts (Planners tab)"),(9,"Venue planners: ask Baldoria on the Water’s coordinators for a meeting with your album (Planners tab)"),(10,"Venue planners: the next two Headwaters Center coordinators (Planners tab)")]:
    W[wi][4].append((t,None,""))
for w in W:
    if w[3].startswith("Evergreen Lake House Wedding Guide"):
        w[4].append(("Pitch Visit Golden a “Getting Married in Golden” guest post with LANZ Photography (Blog tab, More Post Ideas)",None,""))
W[11][4].append(("Optional: Table Mountain Meetings & Events (new)","venue_new","Table Mountain Meetings & Events"))
W[14][4].append(("The Rose wedding is on 15 March: ask the couple for 10 minutes of portraits under the Welcome to Golden arch and by Clear Creek (Venues tab)",None,""))
W[16][4].append(("After The Rose wedding: blog it, add the Golden arch and Clear Creek photos to your Golden posts, send the event team a few photos of their space as a thank-you, and send Visit Golden a sharp arch photo for their weddings page (Instagram tab, Get Out of the Bubble)",None,""))
for t in ["Monday: Drafts: Send the Mag Events and Evergreen Lake House drafts",
          "Tuesday: Drafts: Send the Headwaters Center, Mount Vernon and Applewood drafts",
          "Thursday: Drafts: Send the Harper Bond, Quality Mobile Sound, Denver Botanic Gardens and Blackstone drafts",
          "Friday: Drafts: Send the Dronespire, Blue Spruce and two second shooter drafts (add Ariana’s and Troy’s email addresses first). That’s every draft sent"]:
    W[0][4].append((t,"drafts",""))
# WPJA contest deadlines (from WPJA emails and the posted pattern; the weekly check adds new ones as WPJA announces them)
# Spotlight closes on the 15th each month; Diamond Awards (engagement portraits) close on the last day of each month.
WPJA=[]
for y,m in [(2026,12),(2027,1),(2027,2),(2027,3),(2027,4),(2027,5)]:
    WPJA.append(("Spotlight",datetime.date(y,m,15)))
    nxt=datetime.date(y+(m==12),(m%12)+1,1)
    WPJA.append(("Diamond Awards (engagement)",nxt-datetime.timedelta(days=1)))
# From the WPJA email of 12 Dec 2026
WPJA+=[("Photography Competition v04",datetime.date(2027,1,6)),("Artistic Guild v04",datetime.date(2027,1,13))]
start=datetime.date(2026,11,30)
for name,due in WPJA:
    dl=f"{due.strftime('%a')} {due.day} {due.strftime('%b')}"
    for back,text in [(7,f"WPJA {name}: pick your images this week, due {dl} (Calendar tab, WPJA Contests)"),(0,f"WPJA {name} entries due {dl}")]:
        i=((due-datetime.timedelta(days=back))-start).days//7
        if 0<=i<len(W): W[i][4].append((text,None,""))
def lbl(d): return f"{d.day} {d.strftime('%b')}"
def pop(key,fill="",kind="venue"):
    if not key: return ""
    attr=f' data-fill-{kind}="{H.escape(fill,quote=True)}"' if fill else ""
    return f'<span class="pop" data-script="{key}"{attr}></span>'

# Plain-language pass (29 Nov 2026): every job says what to open and what to do there.
MSG=" The message is ready under “See the message”: copy it, fill in the [brackets], and email it."
WP="Sign in to Squarespace, paste the website prompt from the Start page (“The Website Prompt”) into Claude, and say"
WEBPLAIN={
 "Vendor page: take off the four planners and Rhize, add Exquisite Events and Denver Botanic Gardens (website prompt steps 1 and 2)":
   f"Vendor page: {WP} “Do steps 1 and 2.” Claude takes four planners and Rhize off your Vendors/Venues page and adds Exquisite Events and Denver Botanic Gardens",
 "Broken links on your website (website prompt step 5)":
   f"Broken links: {WP} “Do step 5.” Claude fixes the links listed in “Broken Links on Your Website”",
 "Headings on the home and packages pages, delete the leftover template pages, run the Squarespace SEO checker (SEO tab)":
   f"Page cleanup: {WP} “Fix the headings on my home and packages pages and find the leftover template pages.” Delete the template pages it finds, then run Squarespace’s SEO checklist (“Where to Click in Squarespace”)",
 "Contact form: “Your name” and “Your partner’s name,” plus “How did you hear about us?” Then check the ShootProof questionnaire and contract":
   "Contact form: in Squarespace, change the form’s bride and groom fields to “Your name” and “Your partner’s name,” and add a question, “How did you hear about us?” Then make the same name change in your ShootProof questionnaire and contract template",
 "Home, About and contact page words (SEO tab), plus “2027 dates are open” on the home page":
   f"Website words: {WP} “Add the wording from Words for Your Website on michelleblomberg.com/bergberg/seo.html.” Also add “2027 dates are open” near the top of your home page. The wording is in “Words for Your Website”",
 "Claim Yelp and Bing Places, and set up Bing Webmaster Tools (SEO tab)":
   "Yelp and Bing: claim your free business page on Yelp and on Bing Places, then set up Bing Webmaster Tools. About 20 minutes each. The steps are in “The Free Checklist”",
 "Google Business Profile: services, prices, the LGBTQ+ friendly setting, new photos":
   "Google Business Profile: sign in, add your services and prices, turn on the LGBTQ+ friendly setting, and upload 10 new wedding photos",
 "Venue page intros for Evergreen Lake House, Headwaters Center and Boettcher Mansion":
   f"Venue pages: {WP} “Write a short intro at the top of my Evergreen Lake House, Headwaters Center and Boettcher Mansion pages.” What goes in each is in “Venue Guides”",
 OLD: f"Old blog posts: {WP} “Do step 3.” Claude fixes three posts from “Fix Old Posts”: the settings, the SEO image and the photo descriptions",
 LONG: f"Short blog posts: {WP} “Do step 6.” Claude adds words to five short posts from “Make Short Posts Longer”",
 "Run the Squarespace SEO checker. If posts still need alt text or more words, keep going. If not, the website hour is done.":
   "Run Squarespace’s SEO checklist (“Where to Click in Squarespace”). If posts still need photo descriptions or more words, keep going with steps 3 and 6 of the website prompt. If not, the website work is done",
}
# 6 Dec 2026 check: no website jobs done in the week of 30 Nov, so the list starts again on 7 Dec
WEB=[WEB[0]]+WEB
# 13 Dec 2026 check: still no website jobs done, so the list starts again on 14 Dec
WEB=[WEB[0]]+WEB
# 27 Dec 2026 check: only part of the vendor page is done, so the first website week starts again on 28 Dec
WEB=[WEB[0]]*2+WEB
WEB=[[WEBPLAIN.get(t,t) for t in wk] for wk in WEB]
VENDLEFT=f"Vendor page: almost done. Exquisite is on and three old planners are off. {WP} “Finish steps 1 and 2.” Claude takes off Erica Whatley Events and Rhize Mountain Retreats, and adds Denver Botanic Gardens - York Street"
WEB[4]=[VENDLEFT if t.startswith("Vendor page:") else t for t in WEB[4]]
W[5][4].insert(0,("Monday: If you haven’t heard back from the new inquiry from 6 December (a February wedding at Mount Vernon), send one short, friendly check-in. Then let it go",None,""))
def plain_also(t):
    m=re.match(r"^Monthly check \((.*)\)$",t)
    if m: return f"Monthly check ({m.group(1)}): 20 minutes on “Check Your Progress Each Month”"
    m=re.match(r"^Optional: (.*) \(new\)$",t)
    if m: return f"Optional: introduce yourself to {m.group(1)}, a venue you haven’t worked with. Send your best post from a similar venue and ask about their photographer list (“New Venues, for Later”)"
    m=re.match(r"^Optional: (.*)$",t)
    if m and "(new)" not in t: return f"Optional: drop off brochures at {m.group(1)} or send a hello with a post from there (“Other Venues You Know”)"
    m=re.match(r"^Warm contacts?: (.*)$",t)
    if m: return f"Warm contact: send {m.group(1)} a quick hello and a few recent photos."+MSG
    if t.startswith("Anniversary emails to "): return t+". Send each couple a short happy anniversary note with a favorite photo."+MSG
    if t=="Golden Wedding Show (late Feb, confirm date)": return "Golden Wedding Show: confirm the date and your spot with Jessica at Yeti or Knot Events, and get your marketing kit ready"
    if t=="The Wedding Gathering, 28 Feb": return "The Wedding Gathering is 28 February if you applied in January. Bring your album, brochures and business cards"
    if t.startswith("Ask ") and "show_ask": return t
    return t
for i,w in enumerate(W):
    v,pl,ig,blog,also=w
    vt=v[0]
    if v[1] and v[1]!="drafts" and "See the message" not in vt: vt=vt+"."+MSG
    elif v[1]=="drafts" and "Drafts" not in vt: vt=vt+". It’s in your Gmail Drafts"
    pt=pl[0]
    if pl[1]=="planner_new": pt="Ask a venue coordinator which planners they see most, then send one of them a hello with your best post from that venue (“New Planners to Meet”)"
    elif pl[1]=="drafts" and "Drafts" not in pl[0]: pt=f"Send your note to {pl[0]}. It’s in your Gmail Drafts"
    elif pl[1] in ("planner_note","planner_collab"): pt=f"Send {pl[0]} a short note with photos of their work."+MSG+" Their contact info is on the Planners tab"
    igt=ig
    if ig and not ig.lower().startswith(("catch-up","nothing")): igt=f"Post a carousel: {ig}. Pick 8 to 15 photos, write the caption with the “Caption Formula,” and invite the vendors as collaborators (“Collab Posts”)"
    bt=blog
    if blog: bt=f"Write and post “{blog}.” Brain dump your notes to Claude with the prompt in “Let Claude Write the First Draft,” then follow “How to Write a Post”"
    also=[((plain_also(a[0])+(". It’s in your Gmail Drafts" if a[1]=="drafts" and "Drafts" not in a[0] and not re.match(r"^(Monday|Tuesday|Wednesday|Thursday|Friday): ",a[0]) else "")),a[1],a[2]) for a in also]
    W[i]=((vt,v[1],v[2]),(pt,pl[1]),igt,bt,also)
data=[];rows=[]
for i,(v,p,ig,blog,also) in enumerate(W):
    d=start+datetime.timedelta(days=7*i)
    data.append({"start":d.isoformat(),"label":lbl(d),"venue":v[0],"venueKey":v[1],"venueName":v[2],"planner":p[0],"plannerKey":p[1],"ig":ig,"blog":blog,"also":[{"text":a[0],"key":a[1],"fill":a[2]} for a in also],"web":WEB[i] if i<len(WEB) else []})
    wk=WEB[i] if i<len(WEB) else []
    DN=["Monday","Tuesday","Wednesday","Thursday","Friday","Weekend"]
    slots={n:[] for n in DN}; anyday=[]
    def li(label,text,popstr=""): return f'<li><b>{label}:</b> {H.escape(text)}{popstr}</li>'
    if len(wk)>1:
        for j,t in enumerate(wk): slots[DN[j]].append(li("Website",t))
    elif wk: anyday.append(li("Website",wk[0]))
    slots["Monday"].append(li("Venue",v[0],pop(v[1],v[2])))
    slots["Tuesday"].append(li("Instagram",ig))
    slots["Wednesday"].append(li("Planner",p[0],pop(p[1],p[0] if p[1]!="planner_new" else "","planner")))
    if blog: slots["Thursday"].append(li("Blog post",blog))
    for a_ in also:
        t=a_[0]
        dd=t.split(":")[0]
        lm=re.match(r"^(Monday|Tuesday|Wednesday|Thursday|Friday): ([A-Z][A-Za-z ]{1,20}): (.*)$",t)
        if lm: slots[lm.group(1)].append(li(lm.group(2),lm.group(3),pop(a_[1],a_[2])))
        elif dd=="Monday" and not t.startswith("Monday: Catch-up"): slots["Monday"].insert(0,li("First",t[7:].strip(),pop(a_[1],a_[2])))
        elif dd in ("Monday","Tuesday","Wednesday","Thursday","Friday"): slots[dd].append(li("Blog and Instagram",t[len(dd)+1:].strip(),pop(a_[1],a_[2])))
        elif " entries due " in t:
            wd=t.split(" entries due ")[1][:3]; m={"Mon":"Monday","Tue":"Tuesday","Wed":"Wednesday","Thu":"Thursday","Fri":"Friday"}
            slots[m.get(wd,"Weekend")].append(li("WPJA",t.replace("WPJA ",""),pop(a_[1],a_[2])))
        else: anyday.append(li("Also",t,pop(a_[1],a_[2])))
    body="".join(f'<div class="wday"><h3>{n}</h3><ul class="slist">{"".join(slots[n])}</ul></div>' for n in DN if slots[n])
    if anyday: body+=f'<div class="wday"><h3>Any day this week</h3><ul class="slist">{"".join(anyday)}</ul></div>'
    rows.append(f'<details class="week" data-week="{d.isoformat()}" id="wk-{d.isoformat()}"><summary>Week of {lbl(d)}</summary><div class="wbody">{body}</div></details>')
import os,pathlib
SRC=pathlib.Path(__file__).resolve().parent
OUT=pathlib.Path(os.environ.get('BB_OUT', SRC.parents[1]/'bergberg'))
open(OUT/'weeks.js','w').write("/* Generated from cal.py. One entry per week. */\nwindow.BB_WEEKS="+json.dumps(data,ensure_ascii=False,indent=0)+";\n")
open(SRC/'cal_rows.html','w').write("\n".join(rows))
# Splice the rows into calendar.html so the Calendar tab matches weeks.js
cp=SRC/'calendar.html'; ch=cp.read_text(encoding='utf-8')
a=ch.find('<!--weeks-->')+len('<!--weeks-->'); b=ch.find('<!--/weeks-->')
cp.write_text(ch[:a]+"\n".join(rows)+ch[b:],encoding='utf-8')
print(len(W))
