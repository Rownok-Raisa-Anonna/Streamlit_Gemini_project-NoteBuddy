import streamlit as st
from api_calling import note_generator, audio_transcription, quiz_generator
from PIL import Image

#title
#st.title("NoteBuddy", anchor=False)
st.markdown(
    "<h1 style='text-align: center; color:#26C7C3; font-style: italic; font-family:cursive;'>NoteBuddy</h1>",
    unsafe_allow_html=True
)
st.markdown("<br>", unsafe_allow_html=True)
st.markdown("Upload up to 3 images to generate note summaries & quizzes")
unsafe_allow_html=True
st.divider()


#sidebar

with st.sidebar:
    #st.header("NoteBar")
    st.markdown(
    "<h1 style='color:#26C7C3; font-style: italic; font-family:cursive;'>NoteBar</h1>",
    unsafe_allow_html=True)


    #image
    images = st.file_uploader(
        "Upload photos of your note",
        type= ['jpg','jpeg','png'],
        accept_multiple_files=True
    )
    
    pil_images = []

    for img in images:
        pil_img = Image.open(img)
        pil_images.append(pil_img)
    
    if images:
        if len(images)>3:
            st.error("Upload at max 3 images")
        else:
            st.subheader("Uploaded images:")
            col= st.columns(len(images)) 

            for i,img in enumerate(images):
                with col[i]:
                    st.image(img)


    #difficulty
    selected_option = st.selectbox(
        "Enter difficulty level of your quiz",
        ("Easy", "Medium","Hard"),
        index = None
    )
    if selected_option:
        st.markdown(f"Difficulty Level Selected: **{selected_option}**")

    pressed = st.button("Click to initiate AI")


if pressed:
    if not images:
        st.error("You must upload one image")

    if not selected_option:
        st.error("You must select a difficulty level for quiz")

    if images and selected_option:
        
        #note
        with st.container(border=True):
            #st.subheader("Your Note", anchor=False)
            st.markdown("""<h4 style='color:#26C7C3;font-style: italic;font-family:cursive;margin-bottom:10px;'>Your Note</h4>""",
                        unsafe_allow_html=True)
            
            with st.spinner("AI is writting notes for you"):
                generated_notes = note_generator(pil_images)
                st.markdown(generated_notes)

        
        
        #audio transcrip
        with st.container(border=True):
            #st.subheader("Audio Transcription", anchor=False)
            st.markdown("""<h4 style='color:#26C7C3;font-style: italic;font-family:cursive;margin-bottom:10px;'>Audio Transcription</h4>""",
                        unsafe_allow_html=True)
            
            with st.spinner("AI is making audio for you"):
                #clearing markdown
                generated_notes = generated_notes.replace("#", "")
                generated_notes = generated_notes.replace("*", "")
                generated_notes = generated_notes.replace("-", "")
                generated_notes = generated_notes.replace("`", "")

                audio_transcript = audio_transcription(generated_notes)
                st.audio(audio_transcript)


        #quiz:
        with st.container(border=True):
            #st.subheader(f"Quiz: Difficulty-{selected_option}", anchor=False)
            st.markdown(f"""<h4 style='color:#21CBD1;font-style: italic;font-family:cursive;margin-bottom:10px;'>Quiz (Difficulty-{selected_option})</h4>""",
                        unsafe_allow_html=True)

            with st.spinner("AI is generating quizzes for you"):
                quizzes = quiz_generator(pil_images,selected_option)
                st.markdown(quizzes)