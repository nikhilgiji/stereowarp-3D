using System.IO;
using UnityEngine;

public static class HeightmapLoader
{
    public static float[,] LoadHeightmapFromPNG(string path, float maxHeightMM = 50f)
    {
        if (!File.Exists(path))
        {
            Debug.LogError("Heightmap file not found: " + path);
            return null;
        }

        byte[] fileData = File.ReadAllBytes(path);
        Texture2D tex = new Texture2D(2, 2, TextureFormat.RGBA32, false);
        tex.LoadImage(fileData);

        int width = tex.width;
        int height = tex.height;
        float[,] result = new float[width, height];

        Color[] pixels = tex.GetPixels();

        for (int y = 0; y < height; y++)
        {
            for (int x = 0; x < width; x++)
            {
                Color c = tex.GetPixel(x, y);

                float normalized = (c.r + c.g + c.b) / 3f;

                result[x, y] = normalized * maxHeightMM;
            }
        }

        return result;
    }
}