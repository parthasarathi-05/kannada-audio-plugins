import json,copy,sys
sp=json.load(open('allspecs.json'))
base=sp["Gowris Kitchen Tomato Saaru 4"]
AJ="Vertical single medium shot of the one grandmother, Ajji, completely alone at the firewood stove, facing camera; no other person visible."
PA="Vertical single medium close-up of the one boy, Partha, completely alone in the kitchen standing well away from the stove, facing camera; no other person visible."
def sh(i,s,e,fr,act,d,refs,light="Warm golden window light and firelight.",intent="Step."):
    return dict(id=i,start_ms=s,end_ms=e,intention=intent,framing=fr,action=act,camera_movement="Slow push-in.",lighting=light,reference_ids=refs,dialogue=d,transition="cut")
def aj(i,s,e,act,d,fr=AJ): return sh(i,s,e,fr,act,d,["duo"])
def pa(i,s,e,act,d,fr=PA): return sh(i,s,e,fr,act,d,["partha","duo"],intent="Partha reacts.")
def br(i,s,e,fr,act): return sh(i,s,e,fr,act,"",[],intent="Food close-up.")
HG="soaked brown horse gram"
C={
'u1':dict(t="Mudde Upsaaru 1 - Huruli Boils",obj="Partha asks what is cooking today; Ajji says Mandya special mudde upsaaru and she is boiling soaked horse gram; close-up of horse gram boiling with onion, tomato and garlic; Ajji says once cooked, drain the water separately, that water is the base of upsaaru.",
 sb=[pa("p_ask",0,2500,"Partha runs in excitedly and asks.","ಅಜ್ಜಿ, ಇವತ್ತು ಏನಡುಗೆ?"),
     aj("a_intro",2500,7000,"Ajji smiles and stirs a big pot on the firewood stove.","ಮಂಡ್ಯ ಸ್ಪೆಷಲ್, ಮುದ್ದೆ ಉಪ್ಸಾರು! ನೆನೆಸಿದ ಹುರುಳಿ ಬೇಯಿಸ್ತಿದೀನಿ."),
     br("boil",7000,10000,f"Vertical close-up of a big aluminium pot on the firewood stove: {HG} boiling in plenty of water with sliced onion, chopped tomato and whole garlic pods.","Bubbles rise and the beans roll in the boiling water."),
     aj("a_drain",10000,15000,"Ajji tilts the pot and pours the cooked water through a sieve into another vessel, keeping the beans in the sieve.","ಬೆಂದ ಮೇಲೆ ನೀರು ಬೇರೆ ಬಸೀಬೇಕು. ಅದೇ ಉಪ್ಸಾರಿನ ಕಟ್ಟು.")],
 vd="Mandya special, mudde upsaaru, huruli beyistideeni, neeru bere baseebeku, upsaarina kattu clear."),
'u2':dict(t="Mudde Upsaaru 2 - Masala on the Stone",obj="Ajji roasts dry red chillies, coriander seeds, cumin and pepper; close-up of the spices roasting in an iron pan; Ajji grinds them on the stone with grated coconut, garlic, onion, tamarind and a little cooked horse gram; Partha says it smells lovely.",
 sb=[aj("a_roast",0,5000,"Ajji tosses spices in a small iron pan on the stove.","ಒಣಮೆಣಸು, ಧನಿಯಾ, ಜೀರಿಗೆ, ಮೆಣಸು ಹುರೀಬೇಕು."),
     br("roast",5000,8000,"Vertical close-up of a small black iron pan over the fire with dry red chillies, coriander seeds, cumin seeds and black peppercorns roasting.","The spices crackle and darken slightly with a little smoke."),
     aj("a_grind",8000,12500,"Ajji sits at the flat grinding stone (rubbing stone) and grinds the masala with a stone roller; the paste turns smooth and reddish.","ಕಾಯಿತುರಿ, ಬೆಳ್ಳುಳ್ಳಿ, ಈರುಳ್ಳಿ, ಹುಣಸೆಹಣ್ಣು, ಸ್ವಲ್ಪ ಹುರುಳಿ ಸೇರಿಸಿ ರುಬ್ಬು.",fr="Vertical single medium shot of the one grandmother, Ajji, completely alone sitting at a flat grinding stone on the kitchen floor, facing camera; no other person visible."),
     pa("p_smell",12500,15000,"Partha sniffs the air with closed eyes and smiles.","ಘಮ ಘಮ ಅಂತಿದೆ ಅಜ್ಜಿ!")],
 vd="Onamenasu, dhaniyaa, jeerige, menasu hureebeku, kaayituri, bellulli, hunasehannu, rubbu clear."),
'u3':dict(t="Mudde Upsaaru 3 - Boil, Temper, Palya",obj="Ajji says add the masala and salt to the drained water and boil well; close-up of the reddish upsaaru boiling; Ajji says temper with mustard, curry leaves and onion in oil and the upsaaru is ready; Ajji says add coconut to the leftover horse gram and it becomes palya.",
 sb=[aj("a_boil",0,4500,"Ajji adds the ground masala and a pinch of salt into the pot of drained water and stirs.","ಕಟ್ಟಿಗೆ ಮಸಾಲೆ, ಉಪ್ಪು ಹಾಕಿ ಚೆನ್ನಾಗಿ ಕುದಿಸು."),
     br("saaru",4500,7500,"Vertical close-up of the pot on the firewood stove: thin reddish-brown upsaaru boiling, then a small iron ladle of sizzling mustard seeds, curry leaves and sliced onion in oil is poured in by Ajji's hand only.","The tempering hits the saaru with a sizzle and spreads across the surface."),
     aj("a_temper",7500,11500,"Ajji holds up the empty tempering ladle and smiles proudly.","ಸಾಸಿವೆ, ಕರಿಬೇವು, ಈರುಳ್ಳಿ ಒಗ್ಗರಣೆ ಹಾಕಿದ್ರೆ ಉಪ್ಸಾರು ರೆಡಿ!"),
     aj("a_palya",11500,15000,"Ajji tosses the drained horse gram with grated coconut in a pan.","ಉಳಿದ ಹುರುಳಿಗೆ ಕಾಯಿತುರಿ ಹಾಕಿದ್ರೆ ಪಲ್ಯ!",fr="Vertical single medium shot of the one grandmother, Ajji, completely alone at the stove holding a pan of cooked brown horse gram with white grated coconut, facing camera; no other person visible.")],
 vd="Kattige masaale, uppu haaki kudisu, saasive, karibevu, oggarane haakidre upsaaru ready, ulida hurulige kaayituri, palya clear."),
}

DL="cooked yellow toor dal with small green drumstick leaves (nugge soppu)"
C['n1']=dict(t="Bele Nugge Soppu Upsaaru 1 - Soppu and Bele",obj="Partha asks what is cooking today; Ajji says Mandya special bele nugge soppu upsaaru; Partha says he will pluck the drumstick leaves and does so; close-up of toor dal and drumstick leaves boiling with onion, tomato and garlic.",
 sb=[pa("p_ask",0,2500,"Partha runs in excitedly and asks.","ಅಜ್ಜಿ, ಇವತ್ತು ಏನಡುಗೆ?"),
     aj("a_intro",2500,7000,"Ajji smiles and holds up a bunch of fresh drumstick leaf stalks.","ಮಂಡ್ಯ ಸ್ಪೆಷಲ್, ಬೇಳೆ ನುಗ್ಗೆಸೊಪ್ಪಿನ ಉಪ್ಸಾರು!"),
     pa("p_pluck",7000,11000,"Partha sits on the floor mat and happily strips tiny green drumstick leaves off the thin stalks into a steel bowl.","ನಾನು ಸೊಪ್ಪು ಬಿಡಿಸ್ತೀನಿ ಅಜ್ಜಿ!",fr="Vertical single medium shot of the one boy, Partha, completely alone sitting on a mat on the kitchen floor far from the stove, a steel bowl in front of him; no other person visible."),
     br("boil",11000,15000,"Vertical close-up of a big aluminium pot on the firewood stove: yellow toor dal and lots of small green drumstick leaves boiling in plenty of water with sliced onion, chopped tomato and whole garlic pods.","Bubbles rise; the dal and leaves swirl in the boiling water.")],
 vd="Mandya special, bele nuggesoppina upsaaru, naanu soppu bidisteeni clear.")
C['n2']=dict(t="Bele Nugge Soppu Upsaaru 2 - Drain, Grind, Palya",obj="Ajji drains the cooked water into another vessel and says once cooked, drain the water, that is the upsaaru base; close-up of the cooked dal and leaves in the sieve; Ajji grinds the roasted masala on the stone with coconut, garlic, onion, tamarind and a little cooked dal; Ajji says add coconut to the leftover dal and leaves and it becomes palya.",
 sb=[aj("a_drain",0,5000,"Ajji tilts the pot and pours the cooked water through a sieve into another vessel, keeping the dal and leaves in the sieve.","ಬೆಂದ ಮೇಲೆ ನೀರು ಬೇರೆ ಬಸೀಬೇಕು. ಅದೇ ಉಪ್ಸಾರಿನ ಕಟ್ಟು."),
     br("sieve",5000,7500,f"Vertical close-up of a steel sieve over a vessel holding {DL}; the thin cooked water drips through into the vessel below; no people.","The last drops of water drip down."),
     aj("a_grind",7500,12000,"Ajji grinds the masala with a stone roller on the flat grinding stone; the paste turns smooth and reddish.","ಕಾಯಿತುರಿ, ಬೆಳ್ಳುಳ್ಳಿ, ಈರುಳ್ಳಿ, ಹುಣಸೆಹಣ್ಣು, ಸ್ವಲ್ಪ ಬೇಳೆ ಸೇರಿಸಿ ರುಬ್ಬು.",fr="Vertical single medium shot of the one grandmother, Ajji, completely alone sitting at a flat grinding stone on the kitchen floor, facing camera; no other person visible."),
     aj("a_palya",12000,15000,"Ajji tosses the drained dal and drumstick leaves with white grated coconut in a pan.","ಉಳಿದ ಬೇಳೆ ಸೊಪ್ಪಿಗೆ ಕಾಯಿತುರಿ ಹಾಕಿದ್ರೆ ಪಲ್ಯ!",fr="Vertical single medium shot of the one grandmother, Ajji, completely alone at the stove holding a pan of yellow dal and green drumstick leaves with white grated coconut, facing camera; no other person visible.")],
 vd="Neeru bere baseebeku, upsaarina kattu, kaayituri, bellulli, hunasehannu, swalpa bele serisi rubbu, ulida bele soppige, palya clear.")
t=open('mk3.py').read()
k=sys.argv[1]
if k=='u4':
    c=dict(t="Mudde Upsaaru 4 - Eat and Subscribe",obj="Ajji says hot mudde is ready and calls Partha to eat; close-up of the plate with ragi mudde on banana leaf, a bowl of upsaaru and horse gram palya; Partha dips a small piece of mudde in upsaaru, eats it and swallows; Partha says super, and if you liked mudde upsaaru, like, share and subscribe.",
     sb=[sh("a_call",0,4000,"Vertical single medium shot of the one grandmother, Ajji, completely alone sitting on the mat in the kitchen, facing camera; no other person visible.","Ajji smiles and beckons with her hand.","ಬಿಸಿ ಮುದ್ದೆ ರೆಡಿ. ಬಾ ಪಾರ್ಥಾ, ಊಟ ಮಾಡು.",["duo"],intent="Invitation."),
         sh("plate",4000,6500,"Vertical top-down close-up of a brass plate on a banana leaf: one smooth round reddish-brown ragi mudde, a small steel bowl of thin reddish upsaaru, and a heap of brown horse gram palya with coconut; no people.","Steam rises from the mudde; the upsaaru ripples.","",["mudde_photo","plate_photo"],intent="Food hero shot."),
         sh("p_eat",6500,10000,"Vertical single close-up of the one boy, Partha, completely alone sitting on the mat with the plate in front of him; no other person visible.","Partha pinches a small piece of mudde, dips it in the upsaaru, puts it in his mouth, closes his lips, and swallows it whole in one gulp; his throat bobs; nothing comes out of his mouth; then his eyes go wide with delight.","",["partha","duo"],intent="Taste reaction."),
         sh("p_cta",10000,15000,"Vertical single medium shot of the one boy, Partha, completely alone sitting on the mat, facing camera, clean mouth, big smile; no other person visible.","Partha gives a thumbs up, then waves.","ಸೂಪರ್ ಅಜ್ಜಿ! ಮುದ್ದೆ ಉಪ್ಸಾರು ಇಷ್ಟ ಆದ್ರೆ ಲೈಕ್, ಶೇರ್, ಸಬ್‌ಸ್ಕ್ರೈಬ್ ಮಾಡಿ!",["partha","duo"],intent="Call to action.")],
     vd="Bisi mudde ready, baa Paarthaa, oota maadu, super ajji, mudde upsaaru ishta aadre clear.")
else: c=C[k]
d=copy.deepcopy(base); s=d['production_spec']; d['video_title']="Gowris Kitchen "+c['t']; d.pop('user_intent',None)
s['brief']['objective']=c['obj']
s['brief']['subject']="Fictional cartoon characters Gowri Ajji and Partha cooking Mandya-style "+("toor dal and drumstick leaf" if k.startswith("n") else "horse gram")+" upsaaru and ragi mudde in an old village kitchen."
s['brief']['call_to_action']="Like, share and subscribe, spoken by Partha." if k=='u4' else "none"
s['storyboard']=c['sb']
s['assumptions']=['Traditional Mandya home recipe for upsaaru with ragi mudde; visuals are original.']
s['visual_direction']['concept']="Cosy grandmother cooking Mandya-style upsaaru with satisfying close food shots of each step."
s['audio']['voice_direction']=("Same voices: warm grandmother and bright five-year-old boy. Speak slowly and very clearly in everyday Mandya Kannada. Full vowels at word ends, hold double consonants. "+c['vd']+" No Hindi tone.")[:300]
s['audio']['ambience']="Firewood crackle, boiling bubbles, tempering sizzle."
s['constraints']=[x for x in s['constraints'] if 'ginger' not in x]+[("No ginger, no lemon, no green gram or moong dal anywhere; the dal is yellow toor dal and the greens are drumstick leaves." if k.startswith("n") else "No ginger, no lemon, no green gram or moong dal anywhere; the beans are brown horse gram."),"Each spoken line is spoken entirely within its own shot; the speaker on screen is the one talking."]
if k=='u4':
    s['constraints']+=["Partha SWALLOWS the mudde; he never spits it out, nothing ever comes out of his mouth, no food on his lips, lap or the mat."]
    s['reference_images']+= [dict(id="mudde_photo",role="product",subject_kind="real",description="Photo of real ragi mudde: smooth round reddish-brown ball.",preserve_details=["Smooth round reddish-brown ragi ball"],source=dict(kind="canva_asset",asset_id="MAHcqDQYfms")),
        dict(id="plate_photo",role="product_2",subject_kind="real",description="Photo of a real plate of ragi mudde with saaru.",preserve_details=["Ragi mudde served with thin saaru"],source=dict(kind="canva_asset",asset_id="MAHcqPJqBvU"))]
for b in s['storyboard']:
    w=len(b['dialogue'].split()); du=(b['end_ms']-b['start_ms'])/1000; assert w<=3*du,(b['id'],w,du)
assert len(s['audio']['voice_direction'])<=300 and len(s['visual_direction']['continuity'])<=600
json.dump(d,open(f'spec_{k}.json','w'),ensure_ascii=False)
print(k,len(s['audio']['voice_direction']))
