import Foundation
import AVFoundation

let root = URL(fileURLWithPath: FileManager.default.currentDirectoryPath)
let output = root.appendingPathComponent("technical/revalidation/media-check.json")
let folder = root.appendingPathComponent("evidence/videos")
let files = try FileManager.default.contentsOfDirectory(at: folder, includingPropertiesForKeys: nil)
    .filter { $0.pathExtension == "mp4" }.sorted { $0.lastPathComponent < $1.lastPathComponent }
var rows: [[String: Any]] = []
for file in files {
    let asset = AVURLAsset(url: file)
    let duration = try await asset.load(.duration)
    let generator = AVAssetImageGenerator(asset: asset)
    let (frame, _) = try await generator.image(at: CMTimeMultiplyByFloat64(duration, multiplier: 0.5))
    rows.append(["file": file.lastPathComponent, "durationSeconds": duration.seconds,
                 "decodedMidpointWidth": frame.width, "decodedMidpointHeight": frame.height])
}
try JSONSerialization.data(withJSONObject: rows, options: [.prettyPrinted, .sortedKeys]).write(to: output)
print("Decoded midpoint frames from all \(rows.count) MP4 files.")
