#!/usr/bin/env swift

import AppKit
import Foundation
import WebKit

struct Job: Decodable {
    let html: String
    let output: String
    let width: Double
}

enum RenderError: Error, LocalizedError {
    case invalidArguments
    case invalidManifest
    case snapshotFailed
    case imageEncodingFailed

    var errorDescription: String? {
        switch self {
        case .invalidArguments:
            return "Uso: swift scripts/render_html_manifest.swift <manifest.json>"
        case .invalidManifest:
            return "Não foi possível ler o manifesto JSON."
        case .snapshotFailed:
            return "A captura do WKWebView falhou."
        case .imageEncodingFailed:
            return "Não foi possível codificar a imagem final em PNG."
        }
    }
}

final class BatchRenderer: NSObject, WKNavigationDelegate {
    private let jobs: [Job]
    private let app = NSApplication.shared
    private let window: NSWindow
    private let webView: WKWebView
    private var index = 0
    private var failedJobs: [String] = []

    init(jobs: [Job]) {
        self.jobs = jobs

        let configuration = WKWebViewConfiguration()
        configuration.websiteDataStore = .nonPersistent()
        configuration.preferences.setValue(true, forKey: "developerExtrasEnabled")

        self.webView = WKWebView(
            frame: NSRect(x: 0, y: 0, width: 100, height: 100),
            configuration: configuration
        )
        self.window = NSWindow(
            contentRect: NSRect(x: 0, y: 0, width: 100, height: 100),
            styleMask: [.borderless],
            backing: .buffered,
            defer: false
        )

        super.init()

        self.window.isReleasedWhenClosed = false
        self.window.contentView = webView
        self.window.orderOut(nil)
        self.webView.navigationDelegate = self
    }

    func start() {
        app.setActivationPolicy(.prohibited)
        renderNext()
    }

    private func renderNext() {
        guard index < jobs.count else {
            if failedJobs.isEmpty {
                print("Renderização concluída.")
                app.terminate(nil)
            } else {
                fputs("Falha ao renderizar: \(failedJobs.joined(separator: ", "))\n", stderr)
                exit(1)
            }
            return
        }

        let job = jobs[index]
        print("Renderizando \(job.output)...")
        let width = CGFloat(job.width)
        resizeView(width: width, height: 1200)

        let fileURL = URL(fileURLWithPath: job.html)
        let accessURL = fileURL.deletingLastPathComponent()
        webView.loadFileURL(fileURL, allowingReadAccessTo: accessURL)
    }

    private func resizeView(width: CGFloat, height: CGFloat) {
        let rect = NSRect(x: 0, y: 0, width: width, height: height)
        window.setContentSize(rect.size)
        webView.frame = rect
    }

    private func nextJob(afterFailure failure: Bool = false) {
        if failure {
            failedJobs.append(jobs[index].output)
        }
        index += 1
        renderNext()
    }

    func webView(_ webView: WKWebView, didFinish navigation: WKNavigation!) {
        print("HTML carregado: \(jobs[index].html)")
        DispatchQueue.main.asyncAfter(deadline: .now() + 0.2) { [self] in
            measureSheetSize { [self] size in
                let current = self.jobs[self.index]
                let width = CGFloat(current.width)
                let height = max(CGFloat(size.height), 100)
                self.resizeView(width: width, height: height)

                DispatchQueue.main.asyncAfter(deadline: .now() + 0.2) {
                    self.snapshotCurrent()
                }
            }
        }
    }

    func webView(
        _ webView: WKWebView,
        didFail navigation: WKNavigation!,
        withError error: Error
    ) {
        fputs("Falha de navegação: \(error.localizedDescription)\n", stderr)
        nextJob(afterFailure: true)
    }

    func webView(
        _ webView: WKWebView,
        didFailProvisionalNavigation navigation: WKNavigation!,
        withError error: Error
    ) {
        fputs("Falha provisória de navegação: \(error.localizedDescription)\n", stderr)
        nextJob(afterFailure: true)
    }

    private func measureSheetSize(completion: @escaping (CGSize) -> Void) {
        let js = """
        (() => {
          const el = document.querySelector('main.sheet') || document.body;
          const rect = el.getBoundingClientRect();
          return {
            width: Math.ceil(rect.width),
            height: Math.ceil(rect.height)
          };
        })();
        """

        webView.evaluateJavaScript(js) { result, _ in
            if
                let dict = result as? [String: Any],
                let width = dict["width"] as? Double,
                let height = dict["height"] as? Double
            {
                completion(CGSize(width: width, height: height))
            } else {
                completion(CGSize(width: 794, height: 1200))
            }
        }
    }

    private func snapshotCurrent() {
        let outputURL = URL(fileURLWithPath: jobs[index].output)
        let config = WKSnapshotConfiguration()
        config.rect = webView.bounds
        config.snapshotWidth = NSNumber(value: Float(webView.bounds.width))

        webView.takeSnapshot(with: config) { [self] image, error in
            if let error {
                fputs("Erro ao capturar snapshot: \(error.localizedDescription)\n", stderr)
                self.nextJob(afterFailure: true)
                return
            }

            guard let image else {
                fputs("\(RenderError.snapshotFailed.localizedDescription)\n", stderr)
                self.nextJob(afterFailure: true)
                return
            }

            do {
                try FileManager.default.createDirectory(
                    at: outputURL.deletingLastPathComponent(),
                    withIntermediateDirectories: true,
                    attributes: nil
                )
                try self.saveImage(image, to: outputURL)
                print("PNG salvo em \(outputURL.path)")
                self.nextJob()
            } catch {
                fputs("Erro ao salvar PNG: \(error.localizedDescription)\n", stderr)
                self.nextJob(afterFailure: true)
            }
        }
    }

    private func saveImage(_ image: NSImage, to url: URL) throws {
        guard
            let tiff = image.tiffRepresentation,
            let bitmap = NSBitmapImageRep(data: tiff),
            let pngData = bitmap.representation(using: .png, properties: [:])
        else {
            throw RenderError.imageEncodingFailed
        }

        try pngData.write(to: url)
    }
}

func loadJobs(from manifestPath: String) throws -> [Job] {
    let url = URL(fileURLWithPath: manifestPath)
    let data = try Data(contentsOf: url)
    return try JSONDecoder().decode([Job].self, from: data)
}

guard CommandLine.arguments.count == 2 else {
    fputs("\(RenderError.invalidArguments.localizedDescription)\n", stderr)
    exit(1)
}

let manifestPath = CommandLine.arguments[1]

do {
    let jobs = try loadJobs(from: manifestPath)
    let renderer = BatchRenderer(jobs: jobs)
    DispatchQueue.main.async {
        renderer.start()
    }
    NSApplication.shared.run()
} catch {
    fputs("\(error.localizedDescription)\n", stderr)
    exit(1)
}
