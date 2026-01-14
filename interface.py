import customtkinter as ctk
from customtkinter import filedialog
from PIL import Image
import cv2

from detector import Detector

class App(ctk.CTkToplevel):
    def __init__(self, master=None):
        super().__init__(master)

        # Instance of class for processing apriltags
        self.detector = Detector()

        # frame for holding buttons
        self.button_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.button_frame.pack(side="top", anchor="w", pady=10)

        # button to open image
        self.open_button = ctk.CTkButton(master=self.button_frame, text="Open", command=self.open)
        self.open_button.pack(side="left", padx=5)

        # Label to display image
        self.camera_label = ctk.CTkLabel(self, text="", fg_color="transparent")
        self.camera_label.pack(anchor="n")

    def open(self):
        file = filedialog.askopenfilename(
            title="Select a file",
            filetypes=[("Image Files", "*.png *.jpg *.jpeg")]
        )

        # Creates a new Painting object with the selected file
        if file:

            cv2_image = cv2.imread(file)
            cv2_image = cv2.cvtColor(cv2_image, cv2.COLOR_RGB2BGR)

            detections = self.detector.get_detections(cv2_image)

            for detection in detections:
                image = self.corners(cv2_image, detection)
            image = self.resize(image)

            pil_image = Image.fromarray(image)

            h, w, _ = image.shape

            ctk_image = ctk.CTkImage(
                light_image=pil_image,
                dark_image=pil_image,
                size=(w, h)
            )
            self.camera_label.configure(image=ctk_image)

    def resize(self, image):
        # Getting screen dimensions
        screen_w, screen_h = self.winfo_screenwidth(), self.winfo_screenheight()

        # Getting frame dimensions
        frame_h, frame_w, _ = image.shape

        # factor for difference between the screen and frame dimensions
        w_ratio, h_ratio = screen_w / frame_w, screen_h / frame_h

        # changing frame dimensions by smaller factor so that frame isn't bigger than screen dimensions
        if w_ratio < h_ratio:
            new_size = (int(w_ratio * frame_w), int(w_ratio * frame_h))
        else:
            new_size = (int(h_ratio * frame_w), int(h_ratio * frame_h))

        return cv2.resize(image, new_size)

    def corners(self, image, detection):
        print(detection)
        for i in range(len(detection.corners)):
            cv2.line(
                image,
                (int(detection.corners[i][0]), int(detection.corners[i][1])),
                (int(detection.corners[i-1][0]), int(detection.corners[i-1][1])),
                (255, 0, 0),
                4
            )
        return image

class Root(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.withdraw()  # Hide the root window

    def create_app(self):
        app = App(master=self) # Create app object

        # Set settings and preferences
        app.focus()
        app.title("")
        app.state("zoomed")
        app.mainloop()

root = Root() # Create root object
root.create_app() # Create app and start mainloop