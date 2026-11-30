FROM nginx:alpine
COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY player.html review.html script.html comment.html thumbnail.html index.html README.md MASTER_SPEC.md SPEC.md FINAL_SCRIPT.md FEEDBACK.md scenes.json versions.json cost.html cost.json claims.html claims.json pipeline.html sanity.html sanity.json ai-studio-feedback.html broll.html prerequisites.html prerequisites.json stages.html spec.html release.html /usr/share/nginx/html/
COPY scripts/vo.json /usr/share/nginx/html/scripts/
COPY assets/vo-*.wav assets/vo-*.words.json assets/me.jpg assets/vo.durations.json assets/music.mp3 /usr/share/nginx/html/assets/
COPY assets/media/s01.mp4 assets/media/s11.mp4 assets/media/s15.mp4 assets/media/*.last.jpg /usr/share/nginx/html/assets/media/
COPY assets/media/src/ /usr/share/nginx/html/assets/media/src/
COPY captions/ /usr/share/nginx/html/captions/
COPY assets/broll/*.png /usr/share/nginx/html/assets/broll/
COPY assets/broll/canva/ /usr/share/nginx/html/assets/broll/canva/
COPY docs/ /usr/share/nginx/html/docs/
COPY transcripts/MXze8s-7C7M.txt transcripts/MXze8s-7C7M.srt /usr/share/nginx/html/transcripts/
COPY renders/ /usr/share/nginx/html/renders/
EXPOSE 8080
CMD ["nginx", "-g", "daemon off;"]
