// Copyright Epic Games, Inc. All Rights Reserved.
// Use of this file is governed by the Unreal Engine End User License Agreement in LICENSE.txt (https://www.unrealengine.com/eula), unless a custom license from Epic governs your use.

using UnrealBuildTool;

public class PokemonCrystal3D : ModuleRules
{
	public PokemonCrystal3D(ReadOnlyTargetRules Target) : base(Target)
	{
		PCHUsage = PCHUsageMode.UseExplicitOrSharedPCHs;

		PublicDependencyModuleNames.AddRange(new string[] {
			"Core",
			"CoreUObject",
			"Engine",
			"InputCore",
			"EnhancedInput",
			"AIModule",
			"StateTreeModule",
			"GameplayStateTreeModule",
			"UMG",
			"Slate"
		});

		PrivateDependencyModuleNames.AddRange(new string[] { });

		PublicIncludePaths.AddRange(new string[] {
			"PokemonCrystal3D",
			"PokemonCrystal3D/Variant_Platforming",
			"PokemonCrystal3D/Variant_Platforming/Animation",
			"PokemonCrystal3D/Variant_Combat",
			"PokemonCrystal3D/Variant_Combat/AI",
			"PokemonCrystal3D/Variant_Combat/Animation",
			"PokemonCrystal3D/Variant_Combat/Gameplay",
			"PokemonCrystal3D/Variant_Combat/Interfaces",
			"PokemonCrystal3D/Variant_Combat/UI",
			"PokemonCrystal3D/Variant_SideScrolling",
			"PokemonCrystal3D/Variant_SideScrolling/AI",
			"PokemonCrystal3D/Variant_SideScrolling/Gameplay",
			"PokemonCrystal3D/Variant_SideScrolling/Interfaces",
			"PokemonCrystal3D/Variant_SideScrolling/UI"
		});

		// Uncomment if you are using Slate UI
		// PrivateDependencyModuleNames.AddRange(new string[] { "Slate", "SlateCore" });

		// Uncomment if you are using online features
		// PrivateDependencyModuleNames.Add("OnlineSubsystem");

		// To include OnlineSubsystemSteam, add it to the plugins section in your uproject file with the Enabled attribute set to true
	}
}
