# Change Log

## Unreleased (on "next" branch)

### Added

* The `exif_data` parameter of the file capture functions now also accepts a `PIL.Image.Exif` object.

### Changed

* piexif is now an optional dependency (`pip install picamera2[exif]`). It is only needed when passing a piexif style dictionary as `exif_data`.

## 0.3.39 Beta Release 38

### Added

* The Qt binding (PyQt5, PyQt6, PySide6 or PySide2) used by the standalone Qt preview windows (`Preview.QT`, `Preview.QTGL`, `Preview.QTGL_DIRECT`) and by the unqualified widget names (`QPicamera2`, `QGlPicamera2` etc.) can now be chosen. In order of precedence:
    - `Picamera2.qt_binding`, if the application sets it (e.g. `Picamera2.qt_binding = "PyQt6"`).
    - Otherwise the Qt binding the application has already imported, so Qt apps can simply import their binding before importing the Picamera2 widgets.
    - Otherwise the `PICAMERA2_QT_BINDING` environment variable.
    - Otherwise PyQt5, as before.
    - The choice must be made before importing those widgets or starting a Qt preview. `Picamera2.get_qt_binding()` reports which binding will be used.
    - Note that Python OpenCV currently uses Qt5, so `cv2.imshow` windows will not work alongside Qt previews that use PyQt6 or PySide.
* Explicit PyQt5 widget names `Q5Picamera2`, `QGl5Picamera2`, `QGl5Picamera2Wl` and `QGl5Picamera2WlDirect`, to match the existing PyQt6 and PySide names.

### Changed

* python3-prctl has been replaced and removed as a dependency.

## 0.3.38 Beta Release 37

### Added

* Multi-context support added for DRM previews, including a list_devices() function to return info about attached DRM display devices.

### Changed

* Examples and tests have moved to a separate picamera-examples repository.

## 0.3.37 Beta Release 36

### Added

* Native Wayland preview windows added, which give better performance. These will be used automatically if a Wayland environment is detected.
    - There's a new Preview.QTGL_DIRECT which can be selected when you are *not* using overlays. On Wayland platforms this will improve the rendering performance even more.
    - If there are any problems with the new previews, set environment variable QT_QPA_PLATFORM to "xcb" to revert to the old behaviour.
* Added mu-files DNG writing example. mu-files is not free for larger commercial enterprises, so please check the license before use.

### Changed

* Clearer error message when camera was not detected.
* Bug fixed where opening an already-open camera would fail (correctly), but kill the already-open instance as well!
* YUYV uncompressed output enabled through PyAV.
* Better support for NV12 and NV21 formats.
* imx500 sub-package import time improved.

## 0.3.36 Beta Release 35

### Added

* Add is_mono property to detect monochrome sensors.

### Changed

* Tests/examples fixed for monochrome sensors.

## 0.3.35 Beta Release 34

### Added

### Changed

* IMX500 progress bar can be made to work for non-sudo users.
* Formatting check has been changed over to Ruff.
* Other minor fixes (see commit history).

## 0.3.34 Beta Release 33

### Added

### Changed

* Performance improvements when writing DNG files.
* Fix IMX500 examples for numpy 2.4.1.
* Remove some unnecessary IMX500 related warnings.
* PyavOutput won't output frames until it's seen a keyframe.
* PyavOutput objects can be attached to an encoder after it's been started.
* Hailo device architecture can be tested easily at runtime.
* av module (PyAV) is only imported when necessary.
* Some general improvements to many of the examples.

## 0.3.33 Beta Release 32

### Added

### Changed

* Fix cache flushing problem that was causing GPU to read incorrect values.

## 0.3.32 Beta Release 31

### Added

* force_key_frame() added to Encoder class, so applications can force a key frame in the encoded bitstream.
* New RemoteRequest class enables sending CompletedRequest objects to child processes.
* IMX500 input tensor injection now supported. Example added.

### Changed

* Base Encoder class fixed to make it accept raw and other stream types.
* Legacy tflite_runtime import in examples replaces by the new ai_edge_litert.

## 0.3.31 Beta Release 30

### Added

* Support for writing uncompressed images using PyavOutput (for example, for v4l2 loopback).
* Support for writing HLS and other formats directly using PyavOutput.

### Changed

* Fix saving low resolution stream image in JPEG format.
* Fix incorrect reference counting for Hailo devices.
* Fix video resolution in mp4 file avc1 box.

## 0.3.30 Beta Release 29

### Added

* Test for v4l2 encoder import.
* Make the deprecated logging properties work for classes and instances.
* Don't override LIBCAMERA_RPI_CONFIG_FILE env variable if present.

### Changed

* Fixups when using the new videodev2 packages.
* Fix aegc test to reduce the change of false positives.

## 0.3.29 Beta Release 28

### Added

### Changed

* Fix for startup frames not being recycled.
* Switch from v4l2-python3 to videodev2 library.

## 0.3.28 Beta Release 27

### Added

* Support for encrypted rpks for AI cam.
* Handling for "startup frames" (once committed to libcamera).

### Changed

* Some audio/video bugs fixed, also relating to CircularOutput2.
* Sensor name is now saved as the "Model" in DNG files (requires latest PiDNG).

## 0.3.27 Beta Release 26

### Added

### Changed

* Fixed a couple of bugs in 0.3.26, including failing to set exposure/gain when
  starting the camera.

## 0.3.26 Beta Release 25

### Added

* New SplittableOutput, allows switching between other outputs seamlessly at I frames.
* Support for PySide2, PySide6 and PyQt6 widgets.

### Changed

* YUV420 format can be encoded directly to JPEG now, which uses less memory and is faster.
* Support DRM displays when XB24 is not available.
* Fix V4L2 encoder lock-up when a frame produces no output.
* Ongoing improvements to type hints.

## 0.3.25 Beta Release 24

### Added

* Support for software camera sync.

### Changed

## 0.3.24 Beta Release 23

### Added

* FfmpegOutput support custom audio filter

### Changed

* Updated for newer version of PyAV which we can use to encode
  more efficiently.

## 0.3.23 Beta Release 22

### Added

* rpi::ScalerCrops control support
* Hailo multi-model support
* Stereo preview example script
* Add PyavOutput and a new CircularOutput2
* Allow libav H264 encoder to use V4L2 hardware on VC4 platforms
* bbox-order argument for imx500_object_detection_demo script

### Changed

* Fix ScalerCrops tests
* imx500: Update MAX_NUM_TENSORS and MAX_NUM_DIMENSIONS
* Fix V4L2 encoder not releasing requests

## 0.3.22 Beta Release 21

### Changed

* Add to_tuple methods to libcamera Rectangle and Size types
* Add IMX500 support

## 0.3.21 Beta Release 20

### Changed

* Fixed setup.py for the devices helpers
* Fixed handling of the ScalerCrops control in app_full.py

## 0.3.20 Beta Release 19

### Added

* Initial support for Hailo AI devices, including some examples.
* IMX708 helper class so that the sensor HDR mode can be set with Python.

### Changed

* Improved handling of timeouts when cameras stop responding, including a mechanism for a complete
  reset if requests stop being returned.
* Platform checking more robust.
* Add missing flush parameter to captured_request() (for use with context manager).

## 0.3.19 Beta Release 18

### Added

* Add an example showing how to forward images to other processes using zero-copy.
* Add a context manager method for capturing requests, e.g. `with picam2.captured_request() as r:`
* Encoders can skip frames, e.g. run at half the rate of the camera.

### Changed

* Configuration alignment fixed on Pi 5.
* Improve support for displays without alpha blending.

## 0.3.18 Beta Release 17

### Added

* Yolov5s TensorFlow example.
* MJPEG server example with 90/270 degree rotation.

### Changed

* File descriptor leak fixed when closing DmaAllocator.
* EGL memory leak fied.
* Missing R16 mono raw format added for Pi 5.
* Minor LibavH264Encoder improvements.

## 0.3.17 Beta Release 16

### Added

* Pi 5 users can now request 48-bit RGB outputs (where each R, G and B sample is 16-bit).
* Support for h.264 codec profiles.
* DNG files can be written to ioBytes objects.
* Persistent allocators added.
* Timeout support waiting for asynchronous requests to complete.

### Changed

* FFmpeg thread queue size increased, to suppress warnings and improve behaviour.
* Quality argument is respected properly by start_encoder().

## 0.3.16 Beta Release 15

### Added

### Changed

* A memory leak when using the new DmaAllocator has been fixed, allowing camera mode switches to work indefinitely again.

## 0.3.15 Beta Release 14

### Added

* capture_request() allows you to specify a "no earlier than" timestamp.
* A callback is available in case the FfmpegOutput terminates unexpectedly.

### Changed

* Workaround for V4L2 encoders getting stuck when trying to flush output.
* Fix for PIL version 10.
* Configuration objects work better with the new SensorConfiguration e.g. "picam2.still_configuration.sensor.output_size = (2028, 1520)"
* Updates for the latest libcamera.

## 0.3.14 Beta Release 13

### Added

### Changed

* Add picamera2.allocators package.

## 0.3.13 Beta Release 12

### Added

* Pi 5 support added. Includes platform detection, new raw formats etc.
* Libav encoders added. These will be used as the H264 and MJPEG encoder on Pi 5.

### Changed

* Frame buffers are now cached to improve performance.
* Encoders should no longer drop frames when closed.
* FfmpegOutput should stop properly when there's an audio stream.
* Updates for the latest version of libcamera, including sensor configuration.

## 0.3.12 Beta Release 11

### Added

### Changed

* Small bug that prevented the configuration of USB cams fixed.

## 0.3.11 Beta Release 10

### Added

### Changed

* The search path for tuning files (after the libcamera re-organisation) has been fixed.
* The built-in configuration objects (picamera2.preview_configuration etc.) are updated to work better with raw streams now that the latest libcamera is more efficient when we use them.

## 0.3.10 Beta Release 9

### Added

* Support for running multiple encoders, either on the same or different streams.
* Pathlib objects now supported.

### Changed

* The camera can be stopped more quickly.
* Fix problem passing modes from the sensor mode list to the configure methods.
* H264 encoder quality was having no effect on bitrate - fixed.
* ffmpegoutput - wait correctly for it to finish when we stop it.
* Amount of CMA memory required is reduced for many use cases.

## 0.3.9 Beta Release 8

## Unreleased (on "next" branch)

### Added

* MJPEG server example added that uses the hardware MJPEG encoder.
* Example showing previews from two cameras in a single Qt app.
* H264 encoder can accept a frame time interval to be put in the SPS headers.
* H264 encoder should now advertise the correct level in streams for higher bitrates.
* Exif DateTime and DateTimeOriginal tags are now added.
* H264 encoder now supports a constant quality parameter.

### Changed

* JpegEncoder chooses pixel format automatically from the stream format.
* Work around OpenGL import error on 64-bit OS Lite images.
* FFmpeg: use the audio_samplerate parameter correctly.
* camera_controls are converted to native Python types (tuples, not libcamera.Rectangle objects).
* Camera configuration will fail if an encoder is still running.
* Encoder interface tidied to make it easier to run a second encode "by hand" (example included).
* Picamera2 updated for the latest libcamera which changes colour space handling.
* Encoder outputs no longer close files that they didn't open.
* CircularOutput class now flushes the fifo correctly when outputs are closed.
* Bug fix when capturing several DNG files back to back.

## 0.3.8 Beta Release 7

### Added

* Support for cameras that have autofocus integrated properly with libcamera.
* New switch_mode_and_capture_request method.

### Changed

* Fewer frame drops when recording videos.
* Fixes when closing a preview window with the mouse.

## 0.3.7 Beta Release 6

### Added

* Ability to control via the configuration "queue" parameter whether Picamera2 keeps hold of the last completed request or not. This means you may wait marginally longer for a capture in some use cases, but also that the system cannot give you the frame that arrived slightly before you requested it.

### Changed

* The `Picamera2.start_encoder` function prototype has been made very similar to `Picamera2.start_recording` for consistency. Most existing calls still work, but there are a few call patterns that may need updating. The new prototype is: `start_encoder(self, encoder=None, output=None, pts=None, quality=Quality.MEDIUM)`
* The `Picamera2.wait` function now requires an argument, which is the "job" that was returned to you when you made the asynchronous call, for example instead of
```
picam2.capture_file("test.jpg", wait=False)
metadata = picam2.wait()
```
you would use
```
job = picam2.capture_file("test.jpg", wait=False)
metadata = picam2.wait(job)
```
Please also refer to our updated Qt examples.
* Some bug fixes when starting and stopping encoders.
* Risk of video frame drops during transient busy periods reduced.

## 0.3.6 Beta Release 5

### Added

* The `Picamera2.global_camera_info()` method will return information about all the attached cameras.
* We have introduced the ability to control multiple Picamera2 objects (all opened for different cameras) within the same Python process. They behave independently and can each have their own preview window.
* There is now limited support for USB webcams that deliver MJPEG or YUYV streams. Images can be displayed by the QT (not QTGL) preview.
* Picamera2 objects have a title_fields property which can be set to a list of the metadata fields to display on the preview window title bar (for example `picam2.title_fields = ["ExposureTime", "AnalogueGain"]).

### Changed

* Resources are freed more reliably when Picamera2 objects are closed.

## 0.3.5 Beta Release 4

### Added

### Changed

* Add support for outputting timestamps when using the JPEG encoder for video.
* Fix a bug which prevented the mjpeg_server.py example from working. This has also been added to the automatic test suite so shouldn't get broken again!

## 0.3.4 Beta Release 3

### Added

* Ability to record uncompressed or raw video frames.

### Changed

* Releasing of camera resources has been made more reliable, so once the Picamera2 object has been closed it can be re-opened more reliably (optionally by other processes).
* Logging has been revised to work better with applications already using Python logging.
* Some reporting of, and recovery from, certain error conditions has been improved.
* Large encoded video frames are now split automatically for streaming over UDP.

## 0.3.3 Beta Release 2

### Added

### Changed

* Very minor changes for the latest version of libcamera. "libcamera.ColorSpace.Jpeg()" has become "libcamera.ColorSpace.Sycc()".

## 0.3.2 Beta Release 1

### Added

* All the preview implementations now support a "display transform", allowing the preview image to be horizontally and/or vertically flipped (whilst not affecting the underlying image). The Picamer2.start_preview method allows a libcamera transform to be passed.
* Added APIs to capture and copy buffers/arrays from multiple streams at once: capture_buffers, capture_arrays, switch_mode_and_capture_buffers, switch_mode_and_capture_arrays.
* Allow entries from the sensor_modes property to be used directly as the raw stream configuration.
* Support for version 2.0 tuning files, including a find_tuning_algo method to make them easier to use.
* Demo Qt applications have been moved out of the examples folder to apps. A new "app_full.py" exists which allows phots and videos to be recorded, and gives control through a GUI of various camera and image tuning parameters.
* Added a sensor_modes field to the Picamera2 object. This can be queried to find out exactly what raw camera modes are supported, giving details of the maximum framerate and the field of view.

### Changed

* Installation through pip now avoids installing the Qt and OpenGL dependencies by default. If you want them, use "pip3 install picamera2[gui]" or just do "sudo apt install -y python3-qt5 python3-opengl" first.
* Fixed bug displaying overlays using DRM (pykms seems to have changed underneath us).
* There's been some refactoring which has changed the way asynchronous calls (with wait=False) work. You should now call picam2.wait() to obtain the result, and you can set the signal_function so that you can avoid calling it before it's finished. The previous fields like "async_result" have been removed.
* JpegEncoder defaults to producing YUV420 output now, though the constructor allows other colour subsampling modes to be chosen.
* Fix bug where framerates had to be integer values.
* Fix typo in align_configuration method.
* Allow in-place image manipulation (using the MappedArray class) even when the image rows have padding.

## 0.2.3 Alpha Release 3

### Added

* High level API functions "start_and_capture_file/files", "start_and_record_video" are added for users who need to know less about the Picamera2 internals.
* A very trivial Metadata class is provided that can be used to wrap the metadata dictionaries, for those that prefer this style.
* A Controls class is provided which gives an object-like view to control lists. The class is able to check that the control names are valid.
* Configuration structures are provided so that the Picamera2 object can be configured using the "object" style. Three such instances are embedded in the Picamera2 object, namely preview_configuration, still_configuration and video_configuration.

### Changed

* The start_recording() method accepts an optional configuration.
* The start_preview() method accepts True as an indication to try and autodetect the correct type of preview window. Note that there will be situations where it guesses incorrectly.
* The start() method can optionally be given config and show_preview parameters which will configure the camera and start the preview (if it isn't running already).
* Streams no longer have their widths optimally aligned by default. A separate align_configuration() method can be called to enforce this.
* The preview_configuration(), still_configuration() and video_configuration() methods (xxx_configuration) are renamed to create_xxx_configuration().

## 0.2.2 Alpha Release 2

### Added

* The QPicamera2 widget will now display YUV420 images if the cv2 (OpenCV) module is installed.
* Methods that allow still captures to be saved to files have been updated to accept file-like objects, such as BytesIO.
* NOGUI=1 environmental variable to install without GUI dependencies
* The Picamera2's request_callback has been changed to post_callback. A new pre_callback has been added which runs before images copied for applications.
* Support for multiple outputs for the encoder

### Changed

* The still_configuration defaults now specify the default display and encode streams as none. The resolutions are often so large that the images can be problematic and there are often better alternatives (e.g. specifying a lores stream and displaying that instead).
* The preview window implementations are changed to preserve image aspect ratios which they did not previously. The Qt variants also respect resize events.

## 0.2.1 Alpha Release

### Added

* Everything installable via apt and pip.
* Many new examples.

### Changed

* Revised API - please refer to README.md file and examples.

## 0.1.1 Pre-Alpha Release
