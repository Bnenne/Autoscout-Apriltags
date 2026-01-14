from pupil_apriltags import Detector as TagDetector
import cv2

class Detector:
    def __init__(self, tag_family="tag36h11", nthreads=1, quad_decimate=1.0, quad_sigma=0.0, refine_edges=1, decode_sharpening=0.5, debug=0):
        # Initialize the detector
        self.detector = TagDetector(
            families=tag_family,  # Choose the tag family
            nthreads=nthreads,
            quad_decimate=quad_decimate,
            quad_sigma=quad_sigma,
            refine_edges=refine_edges,
            decode_sharpening=decode_sharpening,
            debug=debug
        )

    def get_detections(self, image):
        image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

        h, w = image.shape

        fx = fy = w
        cx = w / 2
        cy = h / 2

        camera_params = (fx, fy, cx, cy)

        tag_size = 0.165

        return self.detector.detect(
            img=image,
            estimate_tag_pose=True,
            camera_params=camera_params,
            tag_size=tag_size
        )
