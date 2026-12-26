PyQt6 contains over 35 extension modules that wrap the C++ Qt 6 libraries for Python. Below is a breakdown of the primary modules and their core responsibilities, grouped by functionality.

## Core & UI Modules

- QtCore. Provides core non-graphical classes used by all other modules, including the event loop, signals and slots, file I/O, timers, data types, and threading (QThread).
- QtGui. Handles windowing system integration, event handling, 2D graphics (QPainter), fonts, text rendering, and basic imaging.
- QtWidgets. Contains ready-to-use UI components (buttons, labels, dialogs, layouts, and main windows) for building classic desktop-style user interfaces.
- QtQml & QtQuick. Provides the engine and visual components for building modern, fluid, declarative interfaces using QML rather than traditional desktop widgets.
- QtQuickWidgets. Allows you to embed Qt Quick (QML) interfaces directly inside a standard QtWidgets application.

## Graphics, Media & Visualization

- QtSvg & QtSvgWidgets. Enables rendering and displaying Scalable Vector Graphics (SVG) files inside applications.
- QtOpenGL & QtOpenGLWidgets. Integrates hardware-accelerated 2D and 3D OpenGL graphics into Qt windows and widgets.
- QtMultimedia & QtMultimediaWidgets. Handles audio and video playback, recording, and camera access.
- QtSpatialAudio. Creates 3D sound scenes with positional audio sources and room properties like reverb.
- QtPrintSupport. Provides cross-platform support for printing documents and rendering print previews.
- QtPdf & QtPdfWidgets. (Available via the PyQt6-WebEngine add-on) Renders and displays PDF documents.

## Data, Networking & IPC

- QtNetwork. Simplifies network programming with classes for HTTP requests, TCP/IP sockets, UDP, and SSL.
- QtSql. Integrates SQL databases (such as SQLite, PostgreSQL, and MySQL) and connects query results directly to UI views.
- QtXml. Provides parsers (DOM and SAX) for reading and writing XML files.
- QtDBus. Enables inter-process communication (IPC) using the D-Bus protocol, primarily on Linux/Unix systems.
- QtRemoteObjects. Shares a QObject's API (properties, signals, and slots) across different processes or devices.
- QtWebSockets & QtWebChannel. Enables real-time bidirectional web communication and bridges C++/Python objects with HTML/JavaScript.

## Hardware, Sensors & Location

- QtBluetooth & QtNfc. Provides access to local Bluetooth hardware and Near-Field Communication (NFC) tags.
- QtSerialPort. Communicates with hardware and virtual serial ports (e.g., for microcontrollers or industrial equipment).
- QtPositioning. Retrieves geographic location data, satellite information, and area monitoring updates.
- QtSensors. Reads data from device hardware sensors like accelerometers, gyroscopes, and ambient light sensors.

## Developer Tools & Utilities

- QtDesigner. Provides classes to extend Qt Designer or load .ui files dynamically at runtime (often paired with PyQt6.uic).
- QtHelp. Integrates searchable documentation systems and help viewers directly into an application.
- QtTest. Supplies tools and functions for writing unit tests and simulating GUI events.
- QtStateMachine. Provides classes for creating and executing event-driven state graphs.

## Separate Add-On Packages

Several specialized modules are maintained by Riverbank Computing as separate PyPI packages rather than inside the base PyQt6 install:

- PyQt6-WebEngine. Embeds a Chromium-based web browser (QtWebEngineWidgets and QtWebEngineCore).
- PyQt6-Charts. Renders interactive 2D charts (line, bar, pie, scatter, and spline).
- PyQt6-DataVisualization. Creates 3D data visualizations (3D bars, scatter plots, and surface graphs).
- PyQt6-3D. Provides APIs for near-realtime 3D simulation and rendering.
- PyQt6-NetworkAuth. Adds support for OAuth 1 and OAuth 2 authentication flows.
