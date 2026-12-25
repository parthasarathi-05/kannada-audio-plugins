import json,copy,sys
base=json.load(open('x3spec.json'))
AJ="Vertical single medium close-up of the one grandmother, Ajji, completely alone sitting by the puja corner, facing camera, storytelling; no other person visible."
AJ2="Vertical single medium shot of the one grandmother, Ajji, completely alone by the puja corner, facing camera; no other person visible."
PA="Vertical single medium close-up of the one boy, Partha, completely alone sitting on the mat, facing camera; no other person visible."
def aj(i,s,e,act,d,fr=AJ,intent="Narration."): return dict(id=i,start_ms=s,end_ms=e,intention=intent,framing=fr,action=act,camera_movement="Slow push-in.",lighting="Warm lamp glow.",reference_ids=["duo"],dialogue=d,transition="cut")
def pa(i,s,e,act,d,fr=PA,intent="Partha reacts."): return dict(id=i,start_ms=s,end_ms=e,intention=intent,framing=fr,action=act,camera_movement="Locked-off.",lighting="Warm lamp glow.",reference_ids=["duo","partha"],dialogue=d,transition="cut")
def br(i,s,e,fr,act,light,intent="Story flashback."): return dict(id=i,start_ms=s,end_ms=e,intention=intent,framing=fr,action=act,camera_movement="Slow push-in.",lighting=light,reference_ids=[],dialogue="",transition="cut")
def std(a1,bfr,bact,blight,a2,p,pact,aact1="Ajji speaks in a gentle storytelling tone.",aact2="Ajji continues with expressive hands."):
    return [aj("ajji_a",0,5000,aact1,a1),br("flash",5000,8500,bfr,bact,blight),aj("ajji_b",8500,12500,aact2,a2,AJ2),pa("partha_r",12500,15000,pact,p)]
GOLD="Golden storybook light with soft haze."
C={
'y1':dict(title="Rayara Kathe 3 Y1 - Three New Stories",obj="Opening of part 3: Partha asks Ajji to tell more stories of Rayaru; Ajji agrees to tell three new stories today; lamps flicker at the puja corner; Partha says tell quickly.",
 sb=[pa("partha_ask",0,3500,"Partha sits on the mat, folds his hands and pleads with a big smile.","ಅಜ್ಜಿ, ರಾಯರ ಇನ್ನೂ ಕಥೆ ಹೇಳಿ!",intent="Hook: Partha wants more."),
     aj("ajji_ok",3500,9000,"Ajji smiles, holds up three fingers.","ಸರಿ ಪಾರ್ಥಾ. ಇವತ್ತು ಮೂರು ಹೊಸ ಕಥೆ ಹೇಳ್ತೀನಿ."),
     br("lamps",9000,12000,"Vertical close-up of the lit brass oil lamps, marigolds and the small plain silver Brindavana-shaped shrine model at the puja corner; no people.","The lamp flames flicker gently; a jasmine petal falls.","Warm lamp glow.",intent="Mood."),
     pa("partha_quick",12000,15000,"Partha bounces with excitement, hands on knees.","ಬೇಗ ಹೇಳಿ ಅಜ್ಜಿ!")],
 vd="Raayara innu kathe, mooru hosa kathe, bega heli clear."),
'y2':dict(title="Rayara Kathe 3 Y2 - No Rain in Thanjavur",obj="Story 1 of part 3: Ajji says that in a town called Thanjavur it did not rain for many years; flashback of dry cracked fields; the king called Rayaru and begged him to save them; Partha asks what Rayaru did.",
 sb=std("ತಂಜಾವೂರು ಅನ್ನೋ ಊರಲ್ಲಿ, ಬಹಳ ವರ್ಷ ಮಳೆನೇ ಬರಲಿಲ್ಲವಂತೆ.","Vertical wide shot of dry cracked paddy fields and an empty village tank under a harsh pale sky, old South Indian temple tower far away; no people.","Dust blows over the cracked earth; a dry leaf tumbles.","Harsh hazy midday sun, muted dusty colours.","ಅಲ್ಲಿನ ರಾಜ ರಾಯರನ್ನ ಕರೆಸಿ, ಕಾಪಾಡಿ ಅಂತ ಬೇಡಿಕೊಂಡ.","ರಾಯರು ಏನು ಮಾಡಿದ್ರು?","Partha listens wide-eyed, then asks curiously.",aact1="Ajji speaks sadly, shaking her head slowly."),
 vd="Tanjaavooru, male ne baralillavante, raayaranna karesi, kaapaadi clear."),
'y3':dict(title="Rayara Kathe 3 Y3 - The Rain Comes",obj="Ajji says Rayaru did a yaga and prayed to God; flashback of heavy rain falling on the dry fields; Ajji says then it rained heavily and the fields became green; Partha cheers that rain came.",
 sb=std("ರಾಯರು ಯಾಗ ಮಾಡಿ ದೇವರನ್ನ ಪ್ರಾರ್ಥಿಸಿದರು.","Vertical wide shot of the same paddy fields and village tank as heavy rain pours down, puddles forming, tank filling; no people.","Big raindrops splash on the cracked earth and the tank fills with water.","Cool grey rain light turning brighter, fresh colours.","ಆಗ ಧೋ ಅಂತ ಮಳೆ ಬಂತಂತೆ! ಹೊಲ ಎಲ್ಲಾ ಹಸಿರಾಯ್ತು.","ಮಳೆ ಬಂತಾ! ಸೂಪರ್!","Partha claps happily.",aact2="Ajji spreads her hands joyfully like rain falling."),
 vd="Yaaga maadi, dho anta male bantante, hola ellaa hasiraaytu clear."),
'y4':dict(title="Rayara Kathe 3 Y4 - The Pearl Necklace",obj="Ajji says the happy king gave Rayaru a pearl necklace; flashback of a pearl necklace on a silver plate beside a glowing yaga fire pit; Ajji says Rayaru offered that necklace into the yaga fire; Partha is shocked, asks if the necklace burnt.",
 sb=std("ಖುಷಿಯಾದ ರಾಜ ರಾಯರಿಗೆ ಮುತ್ತಿನ ಹಾರ ಕೊಟ್ಟ.","Vertical close-up of a shining pearl and ruby necklace on a silver plate beside a square brick yaga fire pit with bright flames; no people, no hands.","The flames rise and the pearls glint in the firelight.","Warm orange firelight.","ರಾಯರು ಆ ಹಾರನ ಯಾಗದ ಬೆಂಕಿಗೆ ಅರ್ಪಿಸಿಬಿಟ್ರು!","ಅಯ್ಯೋ! ಹಾರ ಸುಟ್ಟೋಯ್ತಾ?","Partha covers his mouth with both hands in surprise, then asks.",aact2="Ajji makes a gentle offering gesture with both hands."),
 vd="Khushiyaada raaja, muttina haara, yaagada benkige arpisibitru clear."),
'y5':dict(title="Rayara Kathe 3 Y5 - Necklace from the Fire",obj="Ajji says the king felt sad, then Rayaru took the necklace out of the fire and gave it back; flashback of the necklace rising from the flames whole and glowing; Ajji says it shone even more than before; Partha marvels that even fire did not burn it.",
 sb=std("ರಾಜನಿಗೆ ಬೇಸರ ಆಯ್ತು. ಆಗ ರಾಯರು ಬೆಂಕಿಯಿಂದ ಹಾರ ತೆಗೆದು ಕೊಟ್ರು.","Vertical close-up of the square brick yaga fire pit; the pearl and ruby necklace rises slowly out of the flames, whole and shining; no people, no hands.","The necklace lifts gently out of the fire, sparkling and unburnt.",GOLD,"ಹಾರ ಮೊದಲಿಗಿಂತ ಹೆಚ್ಚು ಹೊಳೀತಿತ್ತಂತೆ!","ಬೆಂಕಿಲೂ ಸುಡಲಿಲ್ವಾ!","Partha gasps, eyes shining with wonder."),
 vd="Raajanige besara aaytu, benkiyinda haara, modaliginta hechchu holeetittante clear."),
'y6':dict(title="Rayara Kathe 3 Y6 - The Child and the Seekarane",obj="Story 2 of part 3: Ajji says once Rayaru came to a devotee's house for a meal; flashback of a big brass vessel of golden mango seekarane in a village kitchen; Ajji says the little child of that house fell into the seekarane vessel and stopped breathing; Partha worriedly asks what happened next.",
 sb=std("ಇನ್ನೊಂದು ಸಲ, ರಾಯರು ಒಬ್ಬ ಭಕ್ತರ ಮನೆಗೆ ಊಟಕ್ಕೆ ಬಂದಿದ್ರು.","Vertical close-up of a large round brass vessel full of golden mango seekarane on the floor of an old village kitchen, banana leaves and brass tumblers nearby; no people.","Steam-free golden mango pulp ripples slightly; a ladle rests on the rim.","Warm afternoon window light.","ಆ ಮನೆ ಪುಟ್ಟ ಮಗು ಸೀಕರಣೆ ಪಾತ್ರೆಗೆ ಬಿದ್ದು, ಉಸಿರು ನಿಂತುಹೋಯ್ತು.","ಅಯ್ಯೋ! ಆಮೇಲೆ?","Partha looks worried, hands on cheeks.",aact2="Ajji speaks softly and sadly."),
 vd="Bhaktara manege, seekarane paatrege biddu, usiru nintuhoytu clear."),
'y7':dict(title="Rayara Kathe 3 Y7 - Water from the Kamandala",obj="Ajji says Rayaru sprinkled water from his kamandala; flashback of water drops falling from a brass kamandala in golden light; Ajji says the child got up and ran to its mother; Partha says how kind Rayaru is.",
 sb=std("ರಾಯರು ಕಮಂಡಲದ ನೀರು ಚಿಮುಕಿಸಿದರು.","Vertical close-up of a brass kamandala water pot tilting in golden light, sparkling water drops falling; only the pot and water visible, no person, no face.","Glittering water drops fall slowly from the kamandala spout.",GOLD,"ಮಗು ಎದ್ದು, ಅಮ್ಮನ ಹತ್ರ ಓಡಿ ಹೋಯ್ತಂತೆ!","ರಾಯರಿಗೆ ಎಷ್ಟು ಕರುಣೆ ಅಜ್ಜಿ!","Partha smiles with relief and folds his hands.",aact2="Ajji smiles brightly with relief."),
 vd="Kamandalada neeru chimukisidaru, magu eddu, ammana hatra odi hoytante, karune clear."),
'y8':dict(title="Rayara Kathe 3 Y8 - The Stone Where Rama Sat",obj="Story 3 of part 3: Ajji says the stone of Rayaru's Brindavana was brought from the village Madhavaram; flashback of a large smooth rock on a quiet hillside at golden hour; Ajji says Rayaru himself said Sri Rama had sat on that stone; Partha marvels: the stone Rama sat on!",
 sb=std("ರಾಯರ ಬೃಂದಾವನದ ಕಲ್ಲು, ಮಾಧವರಂ ಊರಿಂದ ತಂದಿದ್ದು.","Vertical wide shot of a large smooth grey boulder on a quiet rocky hillside near a small village and a river at golden hour; no people.","Soft wind moves the grass; birds fly past the boulder.","Golden hour sunlight, gentle haze.","ಶ್ರೀರಾಮ ಕೂತಿದ್ದ ಕಲ್ಲು ಅದು ಅಂತ, ರಾಯರೇ ಹೇಳಿದ್ರಂತೆ.","ರಾಮ ಕೂತಿದ್ದ ಕಲ್ಲಾ!","Partha's jaw drops in wonder."),
 vd="Brindaavanada kallu, Maadhavaram, Shreeraama koothidda kallu clear."),
'y9':dict(title="Rayara Kathe 3 Y9 - Om Sri Raghavendraya Namaha",obj="Ending of part 3: Ajji asks Partha to say Om Sri Raghavendraya Namaha; Partha says it with folded hands; then Partha says the channel's line for part three: if you liked Rayaru's story part three, like, share and subscribe, and waves.",
 sb=[aj("ajji_mantra",0,5000,"Ajji smiles and folds her hands, inviting.","ಬಾ ಪಾರ್ಥಾ, ಓಂ ಶ್ರೀ ರಾಘವೇಂದ್ರಾಯ ನಮಃ ಅನ್ನು.",fr="Vertical single medium shot of the one grandmother, Ajji, completely alone sitting on the mat by the puja corner, facing camera; no other person visible."),
     pa("partha_mantra",5000,8500,"Partha kneels before the lit lamps and the small silver Brindavana model, folds his hands, closes his eyes and says it calmly.","ಓಂ ಶ್ರೀ ರಾಘವೇಂದ್ರಾಯ ನಮಃ.",fr="Vertical single medium shot of the one boy, Partha, completely alone kneeling before the puja shelf, three-quarter view; no other person visible.",intent="Devotional moment."),
     pa("partha_cta",8500,15000,"Partha gives a thumbs up, then waves happily.","ರಾಯರ ಕಥೆ ಭಾಗ ಮೂರು ಇಷ್ಟ ಆದ್ರೆ ಲೈಕ್ ಮಾಡಿ, ಶೇರ್ ಮಾಡಿ, ಸಬ್‌ಸ್ಕ್ರೈಬ್ ಮಾಡಿ!",fr="Vertical single medium shot of the one boy, Partha, completely alone standing in the room, facing camera, big smile; no other person visible.",intent="Call to action.")],
 vd="Om Shree Raaghavendraaya Namaha said calmly, Raayara kathe bhaaga mooru clear."),
}

CTA="ಕಥೆ ಇಷ್ಟ ಆದ್ರೆ ಲೈಕ್, ಶೇರ್, ಸಬ್‌ಸ್ಕ್ರೈಬ್ ಮಾಡಿ!"
PST="Vertical single medium shot of the one boy, Partha, completely alone standing in the room, facing camera, big smile; no other person visible."
C['p4a']=dict(title="Rayara Kathe 4 A - The Child and the Seekarane",obj="Start of a 30-second story reel (part 4): Partha asks for one more story; Ajji says once Rayaru came to a devotee's house for a meal; flashback of a big brass vessel of golden mango seekarane in a village kitchen; Ajji says the child of that house fell into the seekarane vessel and stopped breathing.",
 sb=[pa("partha_ask",0,3000,"Partha folds his hands and pleads eagerly.","ಅಜ್ಜಿ, ಇನ್ನೊಂದು ಕಥೆ ಹೇಳಿ!",intent="Hook."),
     aj("ajji_a",3000,8000,"Ajji smiles and begins the story.","ಒಂದು ಸಲ ರಾಯರು ಒಬ್ಬ ಭಕ್ತರ ಮನೆಗೆ ಊಟಕ್ಕೆ ಬಂದಿದ್ರು."),
     br("flash",8000,10500,"Vertical close-up of a large round brass vessel full of golden mango seekarane on the floor of an old village kitchen, banana leaves and brass tumblers nearby; no people.","The golden mango pulp ripples slightly; a ladle rests on the rim.","Warm afternoon window light."),
     aj("ajji_b",10500,15000,"Ajji speaks softly and sadly, hand on her chest.","ಆ ಮನೆ ಮಗು ಸೀಕರಣೆ ಪಾತ್ರೆಗೆ ಬಿದ್ದು, ಉಸಿರು ನಿಂತೋಯ್ತು.",AJ2)],
 vd="Innondu kathe, bhaktara manege oota, seekarane paatrege biddu, usiru nintoytu clear.")
C['p4b']=dict(title="Rayara Kathe 4 B - Water from the Kamandala",obj="End of a 30-second story reel (part 4): Partha worriedly asks what happened next; Ajji says Rayaru sprinkled water from his kamandala; flashback of sparkling water drops falling from a brass kamandala; Ajji says the child got up and ran to its mother; Partha says if you liked the story, like, share and subscribe, and waves.",
 sb=[pa("partha_worry",0,2500,"Partha looks worried, hands on cheeks.","ಅಯ್ಯೋ! ಆಮೇಲೆ?"),
     aj("ajji_a",2500,6500,"Ajji raises a hand gently as if sprinkling water.","ರಾಯರು ಕಮಂಡಲದ ನೀರು ಚಿಮುಕಿಸಿದರು."),
     br("flash",6500,8500,"Vertical close-up of a brass kamandala water pot tilting in golden light, sparkling water drops falling; only the pot and water visible, no person, no hands.","Glittering water drops fall slowly from the spout.",GOLD,intent="Miracle."),
     aj("ajji_b",8500,11000,"Ajji smiles brightly with relief.","ಮಗು ಎದ್ದು, ಅಮ್ಮನ ಹತ್ರ ಓಡಿತಂತೆ!",AJ2),
     pa("partha_cta",11000,15000,"Partha gives a thumbs up, then waves happily.",CTA,fr=PST,intent="Call to action.")],
 vd="Kamandalada neeru chimukisidaru, magu eddu, ammana hatra oditante, kathe ishta aadre clear.")
C['p5a']=dict(title="Rayara Kathe 5 A - The Stone Where Rama Sat",obj="Start of a 30-second story reel (part 5): Partha asks which stone Rayaru's Brindavana is made of; Ajji says it was brought from a village called Madhavaram; flashback of a large smooth boulder on a quiet hillside; Ajji says Rayaru himself said Sri Rama had sat on that stone.",
 sb=[pa("partha_ask",0,3000,"Partha asks curiously, head tilted.","ಅಜ್ಜಿ, ಬೃಂದಾವನ ಯಾವ ಕಲ್ಲು?",intent="Hook."),
     aj("ajji_a",3000,8000,"Ajji points gently into the distance.","ರಾಯರ ಬೃಂದಾವನದ ಕಲ್ಲು, ಮಾಧವರಂ ಅನ್ನೋ ಊರಿಂದ ತಂದಿದ್ದು."),
     br("flash",8000,11000,"Vertical wide shot of a large smooth grey boulder on a quiet rocky hillside near a small village and a river at golden hour; no people.","Soft wind moves the grass; birds fly past the boulder.","Golden hour sunlight, gentle haze."),
     aj("ajji_b",11000,15000,"Ajji folds her hands reverently.","ಶ್ರೀರಾಮ ಕೂತಿದ್ದ ಕಲ್ಲು ಅದು ಅಂತ, ರಾಯರೇ ಹೇಳಿದ್ರಂತೆ.",AJ2)],
 vd="Brindaavana yaava kallu, Maadhavaram, Shreeraama koothidda kallu, raayare helidrante clear.")
C['p5b']=dict(title="Rayara Kathe 5 B - Om Sri Raghavendraya Namaha",obj="End of a 30-second story reel (part 5): Partha marvels, the stone Rama sat on; Ajji asks Partha to say Om Sri Raghavendraya Namaha; Partha says it with folded hands; then Partha says if you liked the story, like, share and subscribe, and waves.",
 sb=[pa("partha_wow",0,2500,"Partha's jaw drops in wonder.","ರಾಮ ಕೂತಿದ್ದ ಕಲ್ಲಾ!"),
     aj("ajji_mantra",2500,7000,"Ajji smiles and folds her hands, inviting.","ಬಾ ಪಾರ್ಥಾ, ಓಂ ಶ್ರೀ ರಾಘವೇಂದ್ರಾಯ ನಮಃ ಅನ್ನು.",fr="Vertical single medium shot of the one grandmother, Ajji, completely alone sitting on the mat by the puja corner, facing camera; no other person visible."),
     pa("partha_mantra",7000,10000,"Partha kneels before the lit lamps, folds his hands, closes his eyes and says it calmly.","ಓಂ ಶ್ರೀ ರಾಘವೇಂದ್ರಾಯ ನಮಃ.",fr="Vertical single medium shot of the one boy, Partha, completely alone kneeling before the lit brass lamps, three-quarter view; no other person visible.",intent="Devotional moment."),
     pa("partha_cta",10000,15000,"Partha gives a thumbs up, then waves happily.",CTA,fr=PST,intent="Call to action.")],
 vd="Raama koothidda kallaa, Om Shree Raaghavendraaya Namaha said calmly, kathe ishta aadre clear.")
k=sys.argv[1]; c=C[k]; d=copy.deepcopy(base); s=d['production_spec']
d['video_title']=c['title']; s['brief']['objective']=c['obj']; s['storyboard']=c['sb']
s['brief']['subject']="Fictional cartoon characters Gowri Ajji and Partha at the home puja corner of an old Karnataka village house, with storybook flashbacks showing only places and objects."
s['brief']['verified_claims']=[]
s['brief']['call_to_action']="Like, share and subscribe, spoken by Partha." if k in ('y9','p4b','p5b') else "none"
s['visual_direction']['setting']="Present: home puja corner of an old village house near Malavalli, Mandya: lit brass oil lamps, marigold and jasmine, tulasi, a small plain silver Brindavana-shaped shrine model (no pictures, no idols, no writing); red-oxide floor, whitewashed wall, dusk window, woven mat. Flashbacks: places and objects of long ago, no people."
s['visual_direction']['look']="Soft rounded 3D animated storybook style matching the reference; present in warm lamp glow; flashbacks with a gentle storybook haze and soft vignette; vertical 9:16, faces in the upper half, bottom fifth kept simple for titles."
s['visual_direction']['continuity']="Each shot shows only one of Ajji or Partha; never both, never a duplicate. Ajji: maroon saree, green blouse, silver bun, red kumkum, gold bangles, no glasses, sitting on the mat. Partha: LIGHT BLUE half-sleeve button shirt and navy shorts, never yellow. Flashbacks contain no people at all."
s['visual_direction']['concept']="Grandma's devotional story time at dusk, with storybook flashbacks."
s['audio']['voice_direction']=("Same voices: warm storyteller grandmother and bright five-year-old boy. Speak slowly and very clearly in Mandya Kannada. Full vowels at word ends, hold double consonants. "+c['vd']+" No Hindi tone, no sing-song.")[:300]
s['audio']['music']="Gentle original devotional-feel instrumental, soft flute and veena, kept low under the speech; no singing."
s['audio']['ambience']="Evening crickets; in flashbacks, matching natural sounds."
s['constraints']=[x for x in s['constraints'] if 'officer' not in x]+["Rayaru the saint is never shown; no deities, idols or pictures of deities.","Any child or person in flashbacks is never shown; flashbacks show only places and objects."]
s['assumptions']=["Flashbacks are artistic storybook depictions of devotional tradition, not historical records."]
assert len(s['audio']['voice_direction'])<=300 and len(s['visual_direction']['continuity'])<=600
for b in s['storyboard']:
    w=len(b['dialogue'].split()); dur=(b['end_ms']-b['start_ms'])/1000
    assert w<=3*dur,(b['id'],w,dur)
d.pop('user_intent',None)
json.dump(d,open(f'spec_{k}.json','w'),ensure_ascii=False,indent=1)
print(k,'ok')
