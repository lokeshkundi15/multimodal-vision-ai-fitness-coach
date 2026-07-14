# P4: Multimodal Vision AI Fitness & Diet Coach Agent

A production-grade **Multimodal Vision AI Agent** built using **Streamlit** and **OpenRouter AI Engine**. The application securely processes user physical posture or meal profile images, converts binary payloads into unified base64 structures, and dispatches multi-part token blocks (`text` instructions paired with `image_url` data buffers) to generate context-aware, hyper-personalized fitness workflows.

## 🚀 Technical Highlights & Workflow
- **Binary Image Serialization:** Encodes raw user images into structured base64 strings (`data:image/jpeg;base64`) ensuring robust over-the-wire token transmission to cloud model nodes.
- **Multimodal Message Formatting:** Constructs advanced nested dictionary structures specifying distinct token types (`type: "text"` and `type: "image_url"`) natively compliant with OpenRouter vision specifications.
- **Stateful Layout Isolation:** Employs Streamlit grid orchestration rules (`st.columns`) to cleanly segregate media presentation containers from dynamic markdown typography suggestions.

## 🛠️ Tech Stack
- **Multimodal AI Base:** OpenRouter Auto Omni Engine Architecture
- **Image Preprocessing:** Python Imaging Library (Pillow) & Base64 Drivers
- **Frontend Layer:** Streamlit Responsive Client Grid Framework
- **Environment Management:** Python-Dotenv Core

## 🏃 Execution Protocol
1. Map out your secure API gateway credential inside your local `.env`:
   ```env
   OPENROUTER_API_KEY=your_secured_openrouter_api_key