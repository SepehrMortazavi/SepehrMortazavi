# Other projects

## Tell me about the 3D-print management system / 3D-Druck-Manager
A Django web application for shared 3D printing at the university, built in a group project (I do not claim sole authorship). Users upload models, an approval workflow follows, PrusaSlicer is automated for slicing, jobs go into printer queues handled by Celery workers, and OctoPrint is used for monitoring. Data is stored in PostgreSQL. It is in use at the university, manages up to six printers and reduced manual preparation time by about 40 percent.

## Tell me about the sustainable 3D-printing study / Nachhaltiger 3D-Druck
A research project at TU Clausthal on resource-aware decisions in FDM 3D printing. The study analysed energy use, material reuse and ecological footprint across 15 print configurations. The public portfolio version includes a G-code toolpath reconstruction and an interactive 3D analysis (Cura, Python). It identified savings potential of up to 20 percent of energy and about 15 percent of material waste.

## Tell me about your robotics and reinforcement learning work / Robotik und RL
I trained a robot arm in simulation with ROS2, Gazebo and MuJoCo using reinforcement learning, for object detection and point-to-point motion. It reached about 85 percent success in approaching the goal over more than 1,000 training episodes. I also built a Django-based robot control application for SO-101 arms with teleoperation, camera calibration, dataset recording and imitation-learning training, with simulation support.

## Have you built something that runs in production? / Produktivsystem?
Yes. Church OS is a platform for events, registration and administration of a church community, built with Next.js, PostgreSQL, Docker and Nginx and running live. The 3D-print management system also runs in production at the university.

## Do you have computer vision experience beyond cells? / Computer Vision?
Yes: a change-detection project that analyses satellite imagery from several sources with vegetation indices (NDVI) and SAR log-ratio methods, with an interactive interface (OpenCV, GDAL, React, Docker).

## What are your public repositories? / Öffentliche Repositories?
The portfolio website lists seven systems: CellCore, the cell segmentation platform (thesis), sustainable 3D printing, the 3D-print manager, robot-arm reinforcement learning, Church OS and change detection. The 3D-print manager source stays private until consent and licence questions are settled.
