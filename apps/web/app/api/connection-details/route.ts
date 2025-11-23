import { AccessToken, RoomServiceClient } from "livekit-server-sdk";
import { NextRequest, NextResponse } from "next/server";

export const dynamic = "force-dynamic";

export async function GET(request: NextRequest) {
  try {
    const { searchParams } = new URL(request.url);
    const agentId = searchParams.get("agentId") || "basic-assistant";

    const API_KEY = process.env.LIVEKIT_API_KEY;
    const API_SECRET = process.env.LIVEKIT_API_SECRET;
    const LIVEKIT_URL = process.env.LIVEKIT_URL;

    if (!API_KEY || !API_SECRET || !LIVEKIT_URL) {
      throw new Error("LIVEKIT_API_KEY, LIVEKIT_API_SECRET, and LIVEKIT_URL must be set");
    }

    const participantIdentity = `user-${Math.floor(Math.random() * 10_000)}`;
    const roomName = `room-${Math.floor(Math.random() * 10_000)}`;

    const at = new AccessToken(API_KEY, API_SECRET, {
      identity: participantIdentity,
    });

    at.addGrant({
      roomJoin: true,
      room: roomName,
      canPublish: true,
      canSubscribe: true,
    });

    // Create room
    const roomService = new RoomServiceClient(LIVEKIT_URL, API_KEY, API_SECRET);
    try {
      await roomService.createRoom({
        name: roomName,
        emptyTimeout: 300,
        maxParticipants: 10,
      });
    } catch (err) {
      console.warn("Room may already exist:", err);
    }

    return NextResponse.json({
      serverUrl: LIVEKIT_URL,
      roomName,
      participantName: participantIdentity,
      participantToken: await at.toJwt(),
    });
  } catch (error) {
    console.error(error);
    return NextResponse.json(
      { error: (error as Error).message },
      { status: 500 }
    );
  }
}
