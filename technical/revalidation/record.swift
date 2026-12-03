import AVFoundation
import AppKit
import CoreVideo
import Foundation

struct Frame: Decodable {
    let file: String
    let milliseconds: Double
}
let args = CommandLine.arguments
guard args.count == 3 else { fatalError("usage: swift record.swift frames.json video.mp4") }
let index = URL(fileURLWithPath: args[1])
let output = URL(fileURLWithPath: args[2])
let frames = try JSONDecoder().decode([Frame].self, from: Data(contentsOf: index))
guard frames.count >= 2 else { fatalError("Need at least two captured frames") }
func load(_ f: Frame) throws -> CGImage {
    let url = index.deletingLastPathComponent().appendingPathComponent(f.file)
    guard let src = CGImageSourceCreateWithURL(url as CFURL, nil),
          let image = CGImageSourceCreateImageAtIndex(src, 0, nil) else { throw CocoaError(.fileReadCorruptFile) }
    return image
}
var width = 0, height = 0
for f in frames {
    let image = try load(f)
    width = max(width,image.width)
    height = max(height,image.height)
}
width += width % 2; height += height % 2
let writer = try AVAssetWriter(outputURL: output, fileType: .mp4)
let input = AVAssetWriterInput(mediaType: .video, outputSettings: [
    AVVideoCodecKey:AVVideoCodecType.h264, AVVideoWidthKey:width, AVVideoHeightKey:height
])
let attrib: [String: Any] = [
    kCVPixelBufferPixelFormatTypeKey as String:kCVPixelFormatType_32BGRA,
    kCVPixelBufferWidthKey as String:width, kCVPixelBufferHeightKey as String:height
]
let adaptor = AVAssetWriterInputPixelBufferAdaptor(assetWriterInput:input,sourcePixelBufferAttributes:attrib)
writer.add(input)
guard writer.startWriting() else { throw writer.error! }
writer.startSession(atSourceTime:.zero)
for f in frames {
    let image = try load(f)
    while !input.isReadyForMoreMediaData {
        guard writer.status == .writing else { throw writer.error ?? CocoaError(.fileWriteUnknown) }
        try await Task.sleep(nanoseconds:2_000_000)
    }
    var optionalBuffer: CVPixelBuffer?
    guard let pool = adaptor.pixelBufferPool, CVPixelBufferPoolCreatePixelBuffer(nil,pool,&optionalBuffer) == kCVReturnSuccess,
          let buffer = optionalBuffer else { fatalError("Pixel buffer allocation failed") }
    CVPixelBufferLockBaseAddress(buffer,[])
    let ctx = CGContext(data:CVPixelBufferGetBaseAddress(buffer),width:width,height:height,bitsPerComponent:8,
                        bytesPerRow:CVPixelBufferGetBytesPerRow(buffer),space:CGColorSpaceCreateDeviceRGB(),
                        bitmapInfo:CGImageAlphaInfo.premultipliedFirst.rawValue | CGBitmapInfo.byteOrder32Little.rawValue)!
    ctx.setFillColor(gray:0.12,alpha:1)
    ctx.fill(CGRect(x:0,y:0,width:width,height:height))
    ctx.draw(image,in:CGRect(x:0,y:height-image.height,width:image.width,height:image.height))
    CVPixelBufferUnlockBaseAddress(buffer,[])
    let time = CMTime(seconds:(f.milliseconds-frames[0].milliseconds)/1000,preferredTimescale:6000)
    guard adaptor.append(buffer,withPresentationTime:time) else { throw writer.error ?? CocoaError(.fileWriteUnknown) }
}
writer.endSession(atSourceTime:CMTime(seconds:(frames.last!.milliseconds-frames[0].milliseconds)/1000+0.12,preferredTimescale:6000))
input.markAsFinished()
await writer.finishWriting()
guard writer.status == .completed else { throw writer.error ?? CocoaError(.fileWriteUnknown) }
print("\(frames.count) frames, \(width) × \(height)")
