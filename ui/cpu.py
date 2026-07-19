"""
ui/cpu.py

XMRigStudio Production CPU Monitor v3.

Displays:
- CPU profile
- Threads
- Hashrate
- Algorithm
- Memory usage
- Huge pages
- Assembly status
- AES status

Production fixes:
- Accepts normalized CPUStats output
- Accepts raw XMRig backend output
- Handles list-based hashrate safely
- Handles list-based hugepages safely
- Prevents PySide6 list conversion errors
- Handles missing backend data
- Live updater compatible

Date: 7-16-2026
"""

from __future__ import annotations


from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QGridLayout,
    QLabel,
    QGroupBox,
    QSizePolicy,
)


from PySide6.QtCore import Qt



class CPUPage(QWidget):


    def __init__(
        self,
        updater,
        parent=None,
    ):

        super().__init__(parent)


        self.updater = updater


        self.setup_ui()


        self.connect_signals()



    # =====================================================
    # UI
    # =====================================================


    def setup_ui(self):


        root = QVBoxLayout(
            self
        )


        root.setContentsMargins(
            20,
            20,
            20,
            20
        )


        root.setSpacing(
            20
        )



        title = QLabel(
            "CPU Mining Information"
        )


        title.setAlignment(
            Qt.AlignCenter
        )


        title.setObjectName(
            "title"
        )


        root.addWidget(
            title
        )



        box = QGroupBox(
            "CPU Backend"
        )


        grid = QGridLayout(
            box
        )


        grid.setContentsMargins(
            20,
            20,
            20,
            20
        )


        grid.setHorizontalSpacing(
            25
        )


        grid.setVerticalSpacing(
            12
        )



        self.cpu_name = QLabel("--")

        self.threads = QLabel("--")

        self.hashrate = QLabel("--")

        self.randomx = QLabel("--")

        self.memory = QLabel("--")

        self.hugepages = QLabel("--")

        self.asm = QLabel("--")

        self.aes = QLabel("--")



        rows = [

            (
                "Processor",
                self.cpu_name
            ),

            (
                "Threads",
                self.threads
            ),

            (
                "Hashrate",
                self.hashrate
            ),

            (
                "Algorithm",
                self.randomx
            ),

            (
                "Memory",
                self.memory
            ),

            (
                "Huge Pages",
                self.hugepages
            ),

            (
                "Assembly",
                self.asm
            ),

            (
                "AES",
                self.aes
            ),

        ]



        for row, (name, widget) in enumerate(rows):


            label = QLabel(
                name + ":"
            )


            label.setAlignment(
                Qt.AlignRight |
                Qt.AlignVCenter
            )


            widget.setTextInteractionFlags(
                Qt.TextSelectableByMouse
            )


            grid.addWidget(
                label,
                row,
                0
            )


            grid.addWidget(
                widget,
                row,
                1
            )



        grid.setColumnStretch(
            1,
            1
        )


        root.addWidget(
            box,
            1
        )


        root.addStretch()



    # =====================================================
    # Signals
    # =====================================================


    def connect_signals(self):


        if not self.updater:

            return



        if hasattr(
            self.updater,
            "cpu_updated"
        ):


            self.updater.cpu_updated.connect(
                self.update_cpu
            )



    # =====================================================
    # Helpers
    # =====================================================


    def find_cpu_backend(
        self,
        data
    ):


        if isinstance(
            data,
            dict
        ):


            if data.get(
                "type"
            ) == "cpu":

                return data



            backends = data.get(
                "backends",
                []
            )


            if isinstance(
                backends,
                list
            ):


                for backend in backends:


                    if (

                        isinstance(
                            backend,
                            dict
                        )

                        and

                        backend.get(
                            "type"
                        )
                        ==
                        "cpu"

                    ):

                        return backend



        elif isinstance(
            data,
            list
        ):


            for backend in data:


                if (

                    isinstance(
                        backend,
                        dict
                    )

                    and

                    backend.get(
                        "type"
                    )
                    ==
                    "cpu"

                ):

                    return backend



        return None



    # =====================================================
    # Update
    # =====================================================


    def update_cpu(
        self,
        data
    ):


        try:


            cpu = self.find_cpu_backend(
                data
            )



            if not cpu:


                print(
                    "CPU page: no backend"
                )


                return



            #
            # Hashrate
            #

            speed = cpu.get(
                "hashrate",
                0
            )


            if isinstance(
                speed,
                list
            ):

                speed = (
                    speed[0]
                    if speed
                    else 0
                )


            try:

                speed = float(
                    speed
                )

            except Exception:

                speed = 0



            #
            # Threads
            #

            threads = cpu.get(
                "threads",
                []
            )


            if not isinstance(
                threads,
                list
            ):

                threads = []



            #
            # Memory
            #

            memory = cpu.get(
                "memory",
                0
            )


            try:

                memory_text = (

                    f"{int(memory) / 1024 / 1024:.1f} MB"

                )


            except Exception:

                memory_text = "--"



            #
            # UI updates
            #

            self.cpu_name.setText(

                str(
                    cpu.get(
                        "profile",
                        "CPU"
                    )
                )

            )



            self.threads.setText(

                str(
                    len(threads)
                )

            )



            self.hashrate.setText(

                f"{speed:.2f} H/s"

            )



            self.randomx.setText(

                str(
                    cpu.get(
                        "algo",
                        "--"
                    )
                )

            )



            self.memory.setText(
                memory_text
            )



            self.hugepages.setText(

                str(
                    cpu.get(
                        "hugepages",
                        "--"
                    )
                )

            )



            self.asm.setText(

                str(
                    cpu.get(
                        "asm",
                        "--"
                    )
                )

            )



            self.aes.setText(

                str(
                    cpu.get(
                        "hw-aes",
                        "--"
                    )
                )

            )



        except Exception as exc:


            print(
                "CPU page update error:",
                exc
            )
