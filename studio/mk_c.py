import json,copy,sys
T=json.load(open('spec_p1a.json'))
LT="Soft warm evening light on a village house veranda, gentle and hopeful."
FR="Vertical medium two-shot: Ajji on the LEFT and the single boy Partha on the RIGHT, sitting together on a woven mat on the veranda of their village house; only these two people, nobody else."
FC="Vertical medium two-shot facing camera: Ajji on the LEFT with palms joined in a namaste and the single boy Partha on the RIGHT, sitting together on the veranda; only these two people."
def A(i,a,b,act,d,fr=FR): return dict(id=i,start_ms=a,end_ms=b,intention="Appeal beat.",framing=fr,action=f"Ajji, the grandmother with bare eyes and no glasses, {act} and speaks in her low elderly voice; Partha listens silently.",camera_movement="Slow push-in.",lighting=LT,reference_ids=["duo","partha"],dialogue=d,transition="cut")
def P(i,a,b,act,d,fr=FR): return dict(id=i,start_ms=a,end_ms=b,intention="Child's question.",framing=fr,action=f"Partha, the little boy, {act} and speaks in his small child voice; Ajji is silent.",camera_movement="Slow push-in.",lighting=LT,reference_ids=["duo","partha"],dialogue=d,transition="cut")
C={}
C['c1']=dict(t="Help Baby Chirasvi 1 - What happened",sp="Partha only shot 1; Ajji only shots 2 and 3",sb=[
 P("q",0,3000,"looks up at Ajji with concern","ಅಜ್ಜಿ, ಯಾಕೆ ಬೇಜಾರಾಗಿದೀಯ?"),
 A("a",3000,9000,"holds her phone face-down in her lap, sighs softly","ಚಿರಸ್ವಿ ಅಂತ ಒಂದು ಪುಟ್ಟ ಪಾಪುಗೆ SMA ಟೈಪ್ ಒನ್ ಅನ್ನೋ ಅಪರೂಪದ ಕಾಯಿಲೆ ಬಂದಿದೆ."),
 A("b",9000,15000,"gently touches Partha's small arm","ಮೈ ಕೈಗೆ ಶಕ್ತಿನೇ ಇಲ್ಲದಂಗೆ ಮಾಡೋ ಕಾಯಿಲೆ. ಬೇಗ ಔಷಧಿ ಕೊಡದಿದ್ರೆ ಜೀವಕ್ಕೇ ಅಪಾಯ.")])
C['c2']=dict(t="Help Baby Chirasvi 2 - The medicine",sp="Partha only shots 1 and 3; Ajji only shots 2 and 4",sb=[
 P("q",0,2500,"leans forward with big hopeful eyes","ಅದಕ್ಕೆ ಔಷಧಿ ಇಲ್ವಾ ಅಜ್ಜಿ?"),
 A("a",2500,8500,"nods slowly and raises one finger","ಇದೆ ಮರಿ. ಜೋಲ್ಜೆನ್ಸ್ಮಾ ಅನ್ನೋ ಇಂಜೆಕ್ಷನ್. ಆದ್ರೆ ಅದಕ್ಕೆ ಹನ್ನೊಂದು ಕೋಟಿ ರೂಪಾಯಿ ಬೇಕು."),
 P("w",8500,10500,"opens his eyes wide in surprise","ಅಯ್ಯೋ! ಅಷ್ಟೊಂದಾ?"),
 A("b",10500,15000,"puts an arm around Partha and smiles hopefully","ಒಬ್ರಿಂದ ಆಗಲ್ಲ. ನಾವೆಲ್ಲಾ ಸ್ವಲ್ಪ ಸ್ವಲ್ಪ ಕೊಟ್ರೆ ಆಗುತ್ತೆ.")])
C['c3']=dict(t="Help Baby Chirasvi 3 - Please help",sp="Ajji only shots 1 and 2; Partha only shot 3",sb=[
 A("a",0,6000,"looks straight at the camera with joined palms","ಎಲ್ರೂ ದಯವಿಟ್ಟು ಚಿರಸ್ವಿ ಜೀವ ಉಳಿಸೋಕೆ ನಿಮ್ಮ ಕೈಲಾದಷ್ಟು ಸಹಾಯ ಮಾಡಿ.",FC),
 A("b",6000,10500,"points down towards the bottom of the frame","ಐಗಿರಿ ಫೌಂಡೇಶನ್ ಮೂಲಕ ಹಣ ಕಳಿಸಬಹುದು. ವಿವರ ಕೆಳಗೆ ಇದೆ.",FC),
 P("cta",10500,15000,"looks at the camera with joined palms","ಸಹಾಯ ಮಾಡಿ, ಎಲ್ರಿಗೂ ಶೇರ್ ಮಾಡಿ, ಪ್ಲೀಸ್!",FC)])
k=sys.argv[1];c=C[k];s=copy.deepcopy(T)
s['brief']['objective']="A gentle appeal: Ajji tells Partha about baby Chirasvi who has SMA Type 1 and needs the Zolgensma injection costing about 11 crore rupees, and asks viewers to help through Aigiri Foundation. "+c['t']
s['brief']['subject']="Fictional cartoon characters Gowri Ajji and her grandson Partha talking on their veranda about a real baby's medical fundraising appeal. The baby is never shown."
s['brief']['call_to_action']="Donate through Aigiri Foundation and share the video." if k=='c3' else "none"
s['brief']['verified_claims']=["The campaign poster supplied by the user: baby Chirasvi has SMA Type 1; Zolgensma injection; total treatment cost Rs 11 crore; donations to Aigiri Foundation."]
s['output']['duration_seconds']=15;s['storyboard']=c['sb']
s['visual_direction']['concept']="A quiet, caring evening talk: grandmother explains a sick baby's need to her grandson, and together they appeal to viewers with folded hands. Hopeful, not frightening."
s['visual_direction']['setting']="Front veranda of an old village house near Malavalli, Mandya: red-oxide floor, woven mat, wooden pillars, potted tulasi, soft evening sky."
s['visual_direction']['continuity']="Exactly one Ajji (left) and exactly one Partha (right), together in every shot, never duplicated, no third person. Ajji: maroon saree, green blouse, silver bun, red kumkum, gold bangles, bare eyes with NO glasses. Partha: LIGHT BLUE half-sleeve shirt, navy shorts."
s['audio']['voice_direction']=f"Two voices: Ajji is a 70-year-old grandmother, low warm caring voice; Partha is a 5-year-old boy, high bright voice. {c['sp']}. Slow, very clear everyday Mandya Kannada; gentle, sincere tone."
assert len(s['audio']['voice_direction'])<=300
s['audio']['music']="Very soft, gentle original flute, hopeful, always far under the voices."
s['audio']['ambience']="Quiet village evening, distant birds."
s['constraints']=["Ajji NEVER wears glasses or spectacles; her eyes are always bare.",
 "Only ONE boy exists: Partha appears exactly once, always to the right of Ajji; never a second boy, twin or copy. Exactly one Ajji. No other people.",
 "No baby, infant, hospital, medicine, syringe or sick person is shown anywhere; no phone screen is visible.",
 "Each line is spoken only by the character the action names, in that character's own voice: grandmother low and elderly, boy high and childlike.",
 "Speech must be the exact Kannada lines, clear and conversational; each line spoken entirely within its own shot.",
 "No captions, subtitles, titles, signs, logos or lettering anywhere.",
 "No crying, nothing frightening; the mood is caring and hopeful.",
 "No food anywhere in the frame."]
s['reference_images']=[r for r in s['reference_images'] if r['id'] in ('duo','partha')]
s['reference_images'][0]['preserve_details'][0]="Gowri Ajji: silver hair bun, red kumkum dot, maroon saree with green blouse, gold bangles, kind round face, bare eyes with no glasses"
s['assumptions']=["Facts come only from the campaign poster the user shared; the baby is not depicted."]
for x in s['storyboard']:
    assert len(x['framing'])<=350
    w=len(x['dialogue'].split()); assert w<=3*(x['end_ms']-x['start_ms'])/1000,(x['id'],w)
json.dump(s,open(f'spec_{k}.json','w'),ensure_ascii=False)
print(k,'ok')
