using System.IO;
using UnityEngine;

public class Level1SequencePlayer : MonoBehaviour
{
    [Header("Dataset")]
    public string sequenceId = "seq_000";
    public int frameIndex = 0;

    [Header("Scene References")]
    public MeshFilter targetMeshFilter;
    public MeshRenderer targetMeshRenderer;

    [Header("Physical Settings")]
    public float bedWidthMM = 200f;
    public float bedDepthMM = 200f;
    public float maxHeightMM = 50f;

    [Header("Material")]
    public Material partMaterial;

    private void Start()
    {
        LoadFrame();
    }

    [ContextMenu("Load Frame")]
    public void LoadFrame()
    {
        string root = Path.Combine(Application.streamingAssetsPath, "intermediate_data/level1");
        string seqPath = Path.Combine(root, sequenceId);
        string heightPath = Path.Combine(seqPath, "heightmaps", $"frame_{frameIndex:000}_height.png");

        Debug.Log("Loading frame from: " + heightPath);

        float[,] heightmap = HeightmapLoader.LoadHeightmapFromPNG(heightPath, maxHeightMM);
        if (heightmap == null) return;

        Debug.Log("Height sample: " + heightmap[128,128]);

        Mesh mesh = HeightmapMeshBuilder.Build(heightmap, bedWidthMM, bedDepthMM);

        targetMeshFilter.sharedMesh = mesh;

        if (partMaterial != null)
        {
            targetMeshRenderer.sharedMaterial = partMaterial;
        }
    }
}