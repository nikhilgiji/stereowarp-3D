using UnityEngine;
using System.Collections.Generic;

public static class HeightmapMeshBuilder
{
    public static Mesh Build(float[,] heightmap, float bedWidthMM, float bedDepthMM)
    {
        int width = heightmap.GetLength(0);
        int height = heightmap.GetLength(1);

        Vector3[] vertices = new Vector3[width * height];
        Vector2[] uvs = new Vector2[width * height];
        int[] triangles = new int[(width - 1) * (height - 1) * 6];

        float dx = bedWidthMM / (width - 1);
        float dz = bedDepthMM / (height - 1);

        int v = 0;
        for (int z = 0; z < height; z++)
        {
            for (int x = 0; x < width; x++)
            {
                float scale = 0.001f; // mm -> meters

                float px = (-bedWidthMM / 2f + x * dx) * scale;
                float py = heightmap[x, z] * scale; // exaggerate height slightly
                float pz = (-bedDepthMM / 2f + z * dz) * scale;
 
                vertices[v] = new Vector3(px, py, pz);
                uvs[v] = new Vector2((float)x / (width - 1), (float)z / (height - 1));
                v++;
            }
        }

        int t = 0;
        for (int z = 0; z < height - 1; z++)
        {
            for (int x = 0; x < width - 1; x++)
            {
                int i = z * width + x;

                triangles[t++] = i;
                triangles[t++] = i + width;
                triangles[t++] = i + 1;

                triangles[t++] = i + 1;
                triangles[t++] = i + width;
                triangles[t++] = i + width + 1;
            }
        }

        Mesh mesh = new Mesh();
        mesh.indexFormat = UnityEngine.Rendering.IndexFormat.UInt32;
        mesh.vertices = vertices;
        mesh.uv = uvs;
        mesh.triangles = triangles;
        mesh.RecalculateNormals();
        mesh.RecalculateBounds();

        return mesh;
    }
}