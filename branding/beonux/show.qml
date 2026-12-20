// SPDX-License-Identifier: MIT
// Beonux OS Calamares installation slideshow (Dusk theme)
import QtQuick 2.0
import calamares.slideshow 1.0

Presentation {
    id: presentation

    function nextSlide() {
        presentation.goToNextSlide();
    }

    Timer {
        id: advanceTimer
        interval: 9000
        running: presentation.activatedInCalamares
        repeat: true
        onTriggered: nextSlide()
    }

    Slide {
        Rectangle {
            anchors.fill: parent
            color: "#0d0d18"
            Column {
                anchors.centerIn: parent
                spacing: 16
                width: parent.width * 0.78
                Image {
                    source: "logo.svg"
                    width: 56
                    height: 78
                    fillMode: Image.PreserveAspectFit
                    anchors.horizontalCenter: parent.horizontalCenter
                }
                Text {
                    text: "A Calm Scrollable-Tiling Desktop"
                    color: "#f3f4f8"
                    font.pixelSize: 24
                    font.bold: true
                    horizontalAlignment: Text.AlignHCenter
                    width: parent.width
                }
                Text {
                    text: "Niri and Beonux Shell give every window clean horizontal space with instant Dusk and Porcelain themes, Kitty, Yazi, and Helix ready out of the box."
                    color: "#a4a6be"
                    font.pixelSize: 15
                    wrapMode: Text.WordWrap
                    horizontalAlignment: Text.AlignHCenter
                    width: parent.width
                }
            }
        }
    }

    Slide {
        Rectangle {
            anchors.fill: parent
            color: "#0d0d18"
            Column {
                anchors.centerIn: parent
                spacing: 16
                width: parent.width * 0.78
                Text {
                    text: "CPU-Tuned Speed. Atomic Reliability."
                    color: "#f3f4f8"
                    font.pixelSize: 24
                    font.bold: true
                    horizontalAlignment: Text.AlignHCenter
                    width: parent.width
                }
                Text {
                    text: "Automatically optimized for x86-64-v3 (including Apple Intel T2) and AMD Zen 4 (znver4), paired with CachyOS BORE kernels, Btrfs zstd:1 snapshots, and fail-safe A/B rollbacks."
                    color: "#a4a6be"
                    font.pixelSize: 15
                    wrapMode: Text.WordWrap
                    horizontalAlignment: Text.AlignHCenter
                    width: parent.width
                }
            }
        }
    }

    Slide {
        Rectangle {
            anchors.fill: parent
            color: "#0d0d18"
            Column {
                anchors.centerIn: parent
                spacing: 16
                width: parent.width * 0.78
                Text {
                    text: "Offline Local AI & Multi-Agent Terminal"
                    color: "#f3f4f8"
                    font.pixelSize: 24
                    font.bold: true
                    horizontalAlignment: Text.AlignHCenter
                    width: parent.width
                }
                Text {
                    text: "Press Super + Space for BeonuxAI and SQLite FTS5 system search, Shift + Tab for inline command suggestions, and Claude Squad to orchestrate parallel coding agents in isolated git worktrees."
                    color: "#a4a6be"
                    font.pixelSize: 15
                    wrapMode: Text.WordWrap
                    horizontalAlignment: Text.AlignHCenter
                    width: parent.width
                }
            }
        }
    }

    Slide {
        Rectangle {
            anchors.fill: parent
            color: "#0d0d18"
            Column {
                anchors.centerIn: parent
                spacing: 16
                width: parent.width * 0.78
                Text {
                    text: "AppImage-First. Zero Listening Ports."
                    color: "#f3f4f8"
                    font.pixelSize: 24
                    font.bold: true
                    horizontalAlignment: Text.AlignHCenter
                    width: parent.width
                }
                Text {
                    text: "Run portable AppImages in ~/Applications, full pacman and AUR inside Distrobox, default-deny nftables firewall, and hybrid post-quantum ML-KEM768 SSH by default."
                    color: "#a4a6be"
                    font.pixelSize: 15
                    wrapMode: Text.WordWrap
                    horizontalAlignment: Text.AlignHCenter
                    width: parent.width
                }
            }
        }
    }
}
