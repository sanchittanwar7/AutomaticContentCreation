import os
from moviepy import (
    ImageClip,
    TextClip,
    CompositeVideoClip,
    concatenate_videoclips,
    vfx
)

def create_animated_image_clip(img_path, title, duration=4, size=(1080, 1920)):
    """
    Creates an animated video clip from a static image.

    This function performs the following steps:
    1.  Loads the image and sets its duration.
    2.  Resizes the image to intelligently cover the entire output frame (e.g., 1080x1920)
        while maintaining its original aspect ratio. This fixes the "zoomed-in" problem.
    3.  Applies a subtle, slow zoom-in effect for animation.
    4.  Overlays a title with a semi-transparent background for better visibility.
    5.  Composites the animated image and text into a final clip of the specified size.
    """
    # 1. Load the image and set its duration
    img_clip = ImageClip(img_path).with_duration(duration)

    # 2. Resize to cover the screen without distortion
    img_w, img_h = img_clip.size
    target_w, target_h = size
    aspect_ratio_img = img_w / img_h
    aspect_ratio_target = target_w / target_h

    if aspect_ratio_img > aspect_ratio_target:
        # Image is wider than the target frame (e.g., a landscape photo for a portrait video)
        resized_clip = img_clip.resized(height=target_h)
    else:
        # Image is taller or has the same aspect ratio
        resized_clip = img_clip.resized(width=target_w)

    # 3. Apply a subtle zoom-in animation
    # animated_clip = resized_clip.fx(vfx.Resize, lambda t: 1 + 0.03 * t) # 3% zoom over duration

    # 4. Create the text overlay
    txt_clip = TextClip(
        text=title,
        # font='Arial-Bold',
        font_size=120,
        color='white',
        bg_color=(0, 0, 0, 128),
        method='caption',
        size=(size[0], None),
        text_align='center',
        margin=(15, 15),
        duration=duration
    )

    # Position the entire text clip in the center of the video frame
    txt_clip = txt_clip.with_position(('center', 'center'))


    # 5. Composite the animated image and the text
    final_clip = CompositeVideoClip([resized_clip, txt_clip], size=size)
    return final_clip

def create_short_video(media_dict, output_path="final_reel.mp4"):
    """
    Stitches together multiple animated image clips to create a single video file.
    """
    clips = []
    
    # Create output directory if it doesn't exist
    output_dir = os.path.dirname(output_path)
    if output_dir and not os.path.exists(output_dir):
        print(f"📁 Creating output directory: {output_dir}")
        os.makedirs(output_dir)

    for place, media in media_dict.items():
        for image_path in media.get('images', []):
            if not os.path.exists(image_path):
                print(f"⚠️ Skipping missing file: {image_path}")
                continue

            print(f"🎞️  Processing: {image_path}")
            try:
                clip = create_animated_image_clip(image_path, place)
                clips.append(clip)
            except Exception as e:
                print(f"❌ Failed to process {image_path}: {e}")

    if not clips:
        print("❌ No valid clips were created. Video generation aborted.")
        return

    print("\n🎬 Concatenating clips into final video...")
    final_video = concatenate_videoclips(clips, method="compose")
    
    print(f"💾 Writing video to {output_path}")
    # Write the final video with high-quality codecs
    final_video.write_videofile(output_path, 
                              fps=24, 
                              codec='libx264', 
                              audio_codec='aac')
    
    print(f"✅ Video created successfully: {output_path}")


# ---------- Test Run ----------
if __name__ == "__main__":
    # --- IMPORTANT ---
    # Replace the placeholder paths below with the actual paths to your images.
    media_dict = {"St James's Park": {'images': ["poi_media/St_James's_Park/St_James's_Park_image_1.jpeg"]}, 'Big Ben (Elizabeth Tower)': {'images': ['poi_media/Big_Ben_(Elizabeth_Tower)/Big_Ben_(Elizabeth_Tower)_image_1.jpeg']}, 'Palace of Westminster': {'images': ['poi_media/Palace_of_Westminster/Palace_of_Westminster_image_1.jpeg']}, 'Westminster Abbey': {'images': ['poi_media/Westminster_Abbey/Westminster_Abbey_image_1.jpeg']}, 'Trafalgar Square': {'images': ['poi_media/Trafalgar_Square/Trafalgar_Square_image_1.jpeg']}}
    
    create_short_video(media_dict, "./poi_media/final_reel.mp4")